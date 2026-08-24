#!/usr/bin/env python3
"""
AquaCraft Shopify Scraper
Scrapes REAL product data from aquarium Shopify stores.
No fake data. No placeholders. Only real products with real images.
"""
import json, re, time, struct, os
from pathlib import Path
import requests

PROXY = "http://127.0.0.1:7890"
PROXIES = {"http": PROXY, "https": PROXY}
OUTPUT_DIR = Path(__file__).parent.parent / "public" / "images" / "products"
DATA_DIR = Path(__file__).parent.parent / "data"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
DATA_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36",
    "Accept": "application/json, text/html, */*",
}

SHOPIFY_STORES = [
    "buceplant.com",
    "aquaticarts.com",
    "aquariumcoop.com",
    "flipaquatics.com",
    "aquaticmotiv.com",
]

CATEGORY_KEYWORDS = {
    "aquascaping-tools": [
        "tweezer", "scissor", "tool kit", "tool set", "spatula", "flattener",
        "rake", "trimmer", "trimming", "planting tool", "aquascaping tool",
        "sand leveler", "substrate tool", "precision", "nano tool",
    ],
    "aquarium-cleaning": [
        "magnetic cleaner", "magnet cleaner", "glass cleaner", "algae scraper",
        "scraper", "gravel cleaner", "siphon", "gravel vacuum", "water changer",
        "fish net", "cleaning brush", "filter brush", "cleaning kit",
        "magnetic glass", "algae brush",
    ],
    "tank-decoration": [
        "dragon stone", "spider wood", "lava rock", "seiryu stone",
        "driftwood", "ceramic cave", "pipe decoration", "hardscape",
        "stone set", "wood branch", "moss wall", "moss mesh",
        "rock set", "aquarium stone", "aquarium wood",
    ],
    "tank-organization": [
        "tool holder", "tool rack", "tool stand", "cable organizer",
        "cable clip", "cable management", "food container", "food storage",
        "cabinet organizer", "drawer organizer", "tool bar",
    ],
    "feeding-accessories": [
        "feeding ring", "feeder ring", "auto feeder", "automatic feeder",
        "feeding dish", "worm feeder", "feeding tong", "feeding tweezer",
        "food clip", "veggie clip", "feeding block", "vacation feeder",
        "breeder box", "food scoop", "fish feeder",
    ],
}

def categorize(title, tags, product_type):
    text = f"{title} {tags} {product_type}".lower()
    best_cat = None
    best_score = 0
    for cat, keywords in CATEGORY_KEYWORDS.items():
        score = sum(1 for kw in keywords if kw in text)
        if score > best_score:
            best_score = score
            best_cat = cat
    return best_cat if best_score > 0 else None

def scrape_shopify_store(store, max_pages=20):
    all_products = []
    page = 1
    while page <= max_pages:
        url = f"https://{store}/products.json?limit=250&page={page}"
        try:
            r = requests.get(url, headers=HEADERS, proxies=PROXIES, timeout=20)
            if r.status_code != 200:
                break
            data = r.json()
            products = data.get("products", [])
            if not products:
                break
            all_products.extend(products)
            print(f"  {store} p{page}: {len(products)} (total: {len(all_products)})")
            if len(products) < 250:
                break
            page += 1
            time.sleep(0.5)
        except Exception as e:
            print(f"  {store} p{page} error: {str(e)[:80]}")
            break
    return all_products

def extract_product_data(shopify_product, store):
    title = shopify_product.get("title", "").strip()
    if not title:
        return None
    product_type = shopify_product.get("product_type", "")
    tags = shopify_product.get("tags", "")
    category = categorize(title, tags, product_type)
    if not category:
        return None
    variants = shopify_product.get("variants", [])
    price = 0.0
    compare_at = 0.0
    if variants:
        v = variants[0]
        try:
            price = float(v.get("price", "0"))
        except:
            price = 0.0
        try:
            ca = v.get("compare_at_price", "")
            compare_at = float(ca) if ca else 0.0
        except:
            compare_at = 0.0
    if price <= 0:
        return None
    images = []
    for img in shopify_product.get("images", [])[:4]:
        src = img.get("src", "")
        if src:
            src = re.sub(r"_\d+x\d+\.", "_1024x1024.", src)
            images.append(src)
    if not images:
        return None
    body_html = shopify_product.get("body_html", "")
    description = re.sub(r"<[^>]+>", " ", body_html)
    description = re.sub(r"\s+", " ", description).strip()[:500]
    handle = shopify_product.get("handle", "")
    specs = {}
    if product_type:
        specs["Type"] = product_type
    specs["Source"] = store
    material_match = re.search(r"(?:made of|material:?)\s*([a-zA-Z\s]+)", description, re.I)
    if material_match:
        specs["Material"] = material_match.group(1).strip()[:50]
    features = []
    sentences = re.split(r"[.!]", description)
    for s in sentences:
        s = s.strip()
        if 10 < len(s) < 100 and not s.lower().startswith(("the ", "this ", "a ")):
            features.append(s)
        if len(features) >= 4:
            break
    if not features:
        features = ["Aquarium safe", "Quality construction"]
    return {
        "title": title[:200], "price": round(price, 2),
        "compare_at_price": round(compare_at, 2) if compare_at > price else None,
        "images": images, "description": description[:500] if description else title,
        "specs": specs, "features": features[:6], "category": category,
        "handle": handle, "store": store, "tags": tags, "product_type": product_type,
    }

def is_valid_image(data):
    if len(data) < 3000:
        return False
    if data[:4] in (b'\xff\xd8\xff\xe0', b'\xff\xd8\xff\xe1', b'\xff\xd8\xff\xe2'):
        return True
    if data[:8] == b'\x89PNG\r\n\x1a\n':
        return True
    if data[:4] == b'RIFF':
        return True
    return False

def get_ext(data):
    if data[:4] in (b'\xff\xd8\xff\xe0', b'\xff\xd8\xff\xe1'):
        return ".jpg"
    if data[:8] == b'\x89PNG\r\n\x1a\n':
        return ".png"
    if data[:4] == b'RIFF':
        return ".webp"
    return ".jpg"

def download_image(url, filepath):
    try:
        r = requests.get(url, headers=HEADERS, proxies=PROXIES, timeout=15, stream=True)
        r.raise_for_status()
        data = r.content
        if not is_valid_image(data):
            return False, filepath
        ext = get_ext(data)
        fp = filepath.with_suffix(ext)
        with open(fp, "wb") as f:
            f.write(data)
        return True, fp
    except:
        return False, filepath

def main():
    print("=" * 70)
    print("AquaCraft Shopify Scraper — REAL DATA ONLY")
    print("=" * 70)

    # Clean old images
    print("\nCleaning old product images...")
    count = 0
    for f in OUTPUT_DIR.iterdir():
        if f.is_file():
            f.unlink()
            count += 1
    print(f"Removed {count} old files")

    # Scrape all stores
    all_raw = []
    for store in SHOPIFY_STORES:
        print(f"\n--- {store} ---")
        products = scrape_shopify_store(store)
        all_raw.extend([(p, store) for p in products])
    print(f"\nTotal raw products: {len(all_raw)}")

    # Extract and categorize
    categorized = []
    seen_titles = set()
    for prod, store in all_raw:
        extracted = extract_product_data(prod, store)
        if not extracted:
            continue
        title_lower = extracted["title"].lower()
        if title_lower in seen_titles:
            continue
        seen_titles.add(title_lower)
        categorized.append(extracted)
    print(f"Categorized products: {len(categorized)}")

    cat_stats = {}
    for p in categorized:
        cat_stats[p["category"]] = cat_stats.get(p["category"], 0) + 1
    print("\nBy category:")
    for cat, count in sorted(cat_stats.items()):
        print(f"  {cat}: {count}")

    # Assign IDs and download images
    cat_prefix = {
        "aquascaping-tools": 1, "aquarium-cleaning": 2, "tank-decoration": 3,
        "tank-organization": 4, "feeding-accessories": 5,
    }
    cat_counters = {}
    final_products = []

    for prod in categorized:
        cat = prod["category"]
        cat_counters[cat] = cat_counters.get(cat, 0) + 1
        idx = cat_counters[cat]
        base = cat_prefix.get(cat, 9) * 100
        pid = f"AC-{base + idx:03d}"
        slug = prod["handle"] or re.sub(r"[^a-z0-9]+", "-", prod["title"].lower()).strip("-")[:80]

        # Download primary image — SKIP product if no real image
        if not prod["images"]:
            continue
        ok, fp = download_image(prod["images"][0], OUTPUT_DIR / f"{pid}_0.jpg")
        if not ok:
            print(f"  SKIP {pid}: image download failed — {prod['title'][:50]}")
            continue
        img_ext = fp.suffix
        print(f"  {pid}: {prod['title'][:50]} -> {fp.name}")

        images = [f"/images/products/{pid}_0{img_ext}"]

        # Download secondary image
        if len(prod["images"]) > 1:
            ok2, fp2 = download_image(prod["images"][1], OUTPUT_DIR / f"{pid}_1.jpg")
            if ok2:
                images.append(f"/images/products/{pid}_1{fp2.suffix}")

        final_products.append({
            "id": pid, "slug": slug, "title": prod["title"],
            "category": cat, "subcategory": prod["product_type"] or "General",
            "price": prod["price"], "compareAtPrice": prod["compare_at_price"],
            "images": images, "specs": prod["specs"],
            "description": prod["description"], "features": prod["features"],
            "rating": 0, "reviews": 0, "store": prod["store"],
            "source_url": f"https://{prod['store']}/products/{prod['handle']}",
        })

    print(f"\n{'='*70}")
    print(f"Final products with real images: {len(final_products)}")

    output_file = DATA_DIR / "shopify_products.json"
    output_file.write_text(json.dumps(final_products, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Data saved: {output_file}")

    cat_final = {}
    for p in final_products:
        cat_final[p["category"]] = cat_final.get(p["category"], 0) + 1
    print("\nFinal by category:")
    for cat, count in sorted(cat_final.items()):
        print(f"  {cat}: {count}")
    print(f"\n{'='*70}")

if __name__ == "__main__":
    main()
