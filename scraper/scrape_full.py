#!/usr/bin/env python3
"""
AquaCraft Full Scraper — Shopify (all stores) + Amazon (gap categories).
1. Scrape ALL products from 5 Shopify stores (aquaticarts, flipaquatics, etc.)
2. Scrape Amazon for tank-organization + feeding-accessories gaps.
3. Download all real images.
4. Generate products.ts with everything combined.
"""
import json, re, time, struct, os
from pathlib import Path
import requests
from bs4 import BeautifulSoup

PROXY = "http://127.0.0.1:7890"
PROXIES = {"http": PROXY, "https": PROXY}
OUTPUT_DIR = Path(__file__).parent.parent / "public" / "images" / "products"
DATA_DIR = Path(__file__).parent.parent / "data"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
DATA_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36",
    "Accept": "application/json, text/html, */*",
    "Accept-Language": "en-US,en;q=0.9",
}

# === SHOPIFY STORES ===
SHOPIFY_STORES = [
    "buceplant.com",
    "aquaticarts.com",
    "aquariumcoop.com",
    "flipaquatics.com",
    "aquaticmotiv.com",
]

# === CATEGORY KEYWORDS ===
CATEGORY_KEYWORDS = {
    "aquascaping-tools": [
        "tweezer", "scissor", "tool kit", "tool set", "spatula", "flattener",
        "rake", "trimmer", "trimming", "planting tool", "aquascaping tool",
        "sand leveler", "substrate tool", "precision", "nano tool",
        "forceps", "clipper", "pruner", "lawn mower",
    ],
    "aquarium-cleaning": [
        "magnetic cleaner", "magnet cleaner", "glass cleaner", "algae scraper",
        "scraper", "gravel cleaner", "siphon", "gravel vacuum", "water changer",
        "fish net", "cleaning brush", "filter brush", "cleaning kit",
        "magnetic glass", "algae brush", "pipe brush", "tank cleaner",
    ],
    "tank-decoration": [
        "dragon stone", "spider wood", "lava rock", "seiryu stone",
        "driftwood", "ceramic cave", "pipe decoration", "hardscape",
        "stone set", "wood branch", "moss wall", "moss mesh",
        "rock set", "aquarium stone", "aquarium wood", "bog wood",
        "malaysian driftwood", "manzanita", "stone showpiece",
    ],
    "tank-organization": [
        "tool holder", "tool rack", "tool stand", "cable organizer",
        "cable clip", "cable management", "food container", "food storage",
        "cabinet organizer", "drawer organizer", "tool bar",
        "organizer", "rack", "holder", "storage", "cable tie",
        "cord management", "wire organizer", "equipment holder",
    ],
    "feeding-accessories": [
        "feeding ring", "feeder ring", "auto feeder", "automatic feeder",
        "feeding dish", "worm feeder", "feeding tong", "feeding tweezer",
        "food clip", "veggie clip", "feeding block", "vacation feeder",
        "breeder box", "food scoop", "fish feeder", "pellet feeder",
        "feeding station", "dispenser",
    ],
}

def categorize(title, tags, ptype):
    text = f"{title} {tags} {ptype}".lower()
    best_cat = None
    best_score = 0
    for cat, keywords in CATEGORY_KEYWORDS.items():
        score = sum(1 for kw in keywords if kw in text)
        if score > best_score:
            best_score = score
            best_cat = cat
    return best_cat if best_score > 0 else None

# === SHOPIFY SCRAPER ===
def scrape_shopify_store(store, max_pages=50):
    all_products = []
    page = 1
    while page <= max_pages:
        url = f"https://{store}/products.json?limit=250&page={page}"
        try:
            r = requests.get(url, headers=HEADERS, proxies=PROXIES, timeout=20)
            if r.status_code != 200:
                print(f"    HTTP {r.status_code}, stopping")
                break
            data = r.json()
            products = data.get("products", [])
            if not products:
                break
            all_products.extend(products)
            print(f"    p{page}: {len(products)} (total: {len(all_products)})")
            if len(products) < 250:
                break
            page += 1
            time.sleep(0.3)
        except Exception as e:
            print(f"    p{page} error: {str(e)[:80]}")
            break
    return all_products

def extract_shopify_product(prod, store):
    title = prod.get("title", "").strip()
    if not title:
        return None
    ptype = prod.get("product_type", "")
    tags = prod.get("tags", "")
    cat = categorize(title, tags, ptype)
    if not cat:
        return None
    variants = prod.get("variants", [])
    price = 0.0
    compare_at = 0.0
    if variants:
        try: price = float(variants[0].get("price", "0"))
        except: price = 0.0
        try:
            ca = variants[0].get("compare_at_price", "")
            compare_at = float(ca) if ca else 0.0
        except: compare_at = 0.0
    if price <= 0:
        return None
    images = []
    for img in prod.get("images", [])[:4]:
        src = img.get("src", "")
        if src:
            src = re.sub(r"_\d+x\d+\.", "_1024x1024.", src)
            images.append(src)
    if not images:
        return None
    body = prod.get("body_html", "")
    desc = re.sub(r"<[^>]+>", " ", body)
    desc = re.sub(r"\s+", " ", desc).strip()[:500]
    handle = prod.get("handle", "")
    specs = {}
    if ptype: specs["Type"] = ptype
    specs["Source"] = store
    features = []
    for s in re.split(r"[.!]", desc):
        s = s.strip()
        if 10 < len(s) < 100:
            features.append(s)
        if len(features) >= 4: break
    if not features:
        features = ["Aquarium safe", "Quality construction"]
    return {
        "title": title[:200], "price": round(price, 2),
        "compare_at": round(compare_at, 2) if compare_at > price else None,
        "images": images, "description": desc or title,
        "specs": specs, "features": features[:6], "category": cat,
        "handle": handle, "store": store, "ptype": ptype,
    }

# === AMAZON SCRAPER (for gaps) ===
AMAZON_QUERIES = {
    "tank-organization": [
        "aquarium tool holder stand",
        "magnetic tool bar aquarium",
        "airtight fish food container",
        "aquarium cable organizer clips",
        "aquarium cabinet organizer",
        "wall mount tool rack aquarium",
        "fish food dispenser container",
        "cable management sleeve aquarium",
        "rotating tool stand aquarium",
        "fish food storage containers set",
        "suction cup cable organizer aquarium",
        "magnetic tool strip aquarium",
        "cable tie mounting kit aquarium",
        "wall mount fish food container",
        "tank rim tool holder clip aquarium",
    ],
    "feeding-accessories": [
        "aquarium feeding ring",
        "feeding tweezers aquarium long",
        "automatic fish feeder aquarium",
        "aquarium feeding dish suction cup",
        "worm feeder cone aquarium",
        "feeding tweezers set aquarium",
        "fish food container set 3 pack",
        "aquarium feeding station",
        "pellet feeder spoon aquarium",
        "vegetable clip aquarium fish",
        "vacation feeding block aquarium",
        "dual automatic fish feeder",
        "curved feeding tweezers aquarium",
        "breeder feeder box aquarium",
        "fish food measuring scoop",
        "feeding tongs aquarium long",
    ],
}

def search_amazon(query):
    url = f"https://www.amazon.com/s?k={requests.utils.quote(query)}"
    try:
        r = requests.get(url, headers=HEADERS, proxies=PROXIES, timeout=20)
        if "captcha" in r.text.lower():
            print("    CAPTCHA! Waiting 30s...")
            time.sleep(30)
            r = requests.get(url, headers=HEADERS, proxies=PROXIES, timeout=20)
        soup = BeautifulSoup(r.text, "html.parser")
        items = soup.select('[data-component-type="s-search-result"]')
        results = []
        for item in items[:5]:
            title_el = item.select_one("h2 a span") or item.select_one("h2 span")
            title = title_el.get_text(strip=True) if title_el else ""
            if not title: continue
            price_el = item.select_one(".a-price .a-offscreen")
            price_text = price_el.get_text(strip=True) if price_el else ""
            price = 0.0
            if price_text:
                m = re.search(r"[\d.]+", price_text.replace(",", ""))
                if m: price = float(m.group())
            if price <= 0: continue
            img_el = item.select_one("img.s-image")
            img_url = img_el.get("src", "") if img_el else ""
            if img_url and "._AC_" in img_url:
                img_url = re.sub(r"\._AC_\w+_\.", "._AC_SL1000_.", img_url)
            if not img_url: continue
            link_el = item.select_one("h2 a")
            handle = ""
            if link_el:
                href = link_el.get("href", "")
                handle = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:80]
            results.append({
                "title": title[:200], "price": round(price, 2),
                "images": [img_url], "description": title,
                "specs": {"Source": "amazon.com"}, "features": ["Quality construction", "Aquarium safe"],
                "handle": handle, "store": "amazon.com", "ptype": "",
            })
        return results
    except Exception as e:
        print(f"    Amazon error: {str(e)[:80]}")
        return []

# === IMAGE DOWNLOAD ===
def is_valid_image(data):
    if len(data) < 3000: return False
    if data[:4] in (b'\xff\xd8\xff\xe0', b'\xff\xd8\xff\xe1', b'\xff\xd8\xff\xe2'): return True
    if data[:8] == b'\x89PNG\r\n\x1a\n': return True
    if data[:4] == b'RIFF': return True
    return False

def get_ext(data):
    if data[:4] in (b'\xff\xd8\xff\xe0', b'\xff\xd8\xff\xe1'): return ".jpg"
    if data[:8] == b'\x89PNG\r\n\x1a\n': return ".png"
    if data[:4] == b'RIFF': return ".webp"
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

# === MAIN ===
def main():
    print("=" * 70)
    print("AquaCraft Full Scraper — Shopify + Amazon")
    print("=" * 70)

    # Clean old images
    print("\nCleaning old images...")
    count = 0
    for f in OUTPUT_DIR.iterdir():
        if f.is_file():
            f.unlink()
            count += 1
    print(f"Removed {count} old files")

    all_products = []

    # === 1. SHOPIFY ===
    print("\n=== PHASE 1: Shopify Stores ===\n")
    for store in SHOPIFY_STORES:
        print(f"--- {store} ---")
        raw = scrape_shopify_store(store)
        print(f"  Raw products: {len(raw)}")
        for prod in raw:
            extracted = extract_shopify_product(prod, store)
            if extracted:
                all_products.append(extracted)
        print(f"  Categorized: {sum(1 for p in all_products if p['store'] == store)}")
        time.sleep(1)

    print(f"\nShopify total categorized: {len(all_products)}")

    # === 2. AMAZON (gaps) ===
    print("\n=== PHASE 2: Amazon (gap categories) ===\n")
    existing_cats = {}
    for p in all_products:
        existing_cats[p["category"]] = existing_cats.get(p["category"], 0) + 1
    print("Current counts:")
    for k, v in sorted(existing_cats.items()):
        print(f"  {k}: {v}")

    for cat, queries in AMAZON_QUERIES.items():
        print(f"\n--- Amazon: {cat} ---")
        cat_count = 0
        for q in queries:
            if cat_count >= 20:
                break
            print(f"  Search: '{q}'")
            results = search_amazon(q)
            for r in results:
                if cat_count >= 20:
                    break
                r["category"] = cat
                # Check title not duplicate
                if not any(p["title"].lower() == r["title"].lower() for p in all_products):
                    all_products.append(r)
                    cat_count += 1
                    print(f"    + {r['title'][:60]} (${r['price']})")
            time.sleep(2)
        print(f"  Added: {cat_count}")

    # === 3. DEDUP & LIMIT ===
    print("\n=== PHASE 3: Dedup & Limit ===\n")
    MAX_PER_CAT = 30
    cat_counts = {}
    seen_titles = set()
    filtered = []
    for p in all_products:
        t = p["title"].lower()
        if t in seen_titles:
            continue
        seen_titles.add(t)
        cat = p["category"]
        if cat_counts.get(cat, 0) >= MAX_PER_CAT:
            continue
        cat_counts[cat] = cat_counts.get(cat, 0) + 1
        filtered.append(p)

    print(f"After dedup/limit: {len(filtered)}")
    for k, v in sorted(cat_counts.items()):
        print(f"  {k}: {v}")

    # === 4. DOWNLOAD IMAGES & ASSIGN IDs ===
    print("\n=== PHASE 4: Download Images ===\n")
    cat_prefix = {
        "aquascaping-tools": 1, "aquarium-cleaning": 2, "tank-decoration": 3,
        "tank-organization": 4, "feeding-accessories": 5,
    }
    cat_counters = {}
    final = []
    featured_ids = set()
    cat_featured = set()

    for p in filtered:
        cat = p["category"]
        cat_counters[cat] = cat_counters.get(cat, 0) + 1
        idx = cat_counters[cat]
        base = cat_prefix.get(cat, 9) * 100
        pid = f"AC-{base + idx:03d}"

        # Download primary image
        if not p["images"]:
            continue
        ok, fp = download_image(p["images"][0], OUTPUT_DIR / f"{pid}_0.jpg")
        if not ok:
            print(f"  SKIP {pid}: no image — {p['title'][:50]}")
            continue
        img_ext = fp.suffix

        images = [f"/images/products/{pid}_0{img_ext}"]

        # Download secondary image
        if len(p["images"]) > 1:
            ok2, fp2 = download_image(p["images"][1], OUTPUT_DIR / f"{pid}_1.jpg")
            if ok2:
                images.append(f"/images/products/{pid}_1{fp2.suffix}")

        # Featured: first product per category
        if cat not in cat_featured:
            featured_ids.add(pid)
            cat_featured.add(cat)

        final.append({
            "id": pid,
            "slug": p.get("handle") or re.sub(r"[^a-z0-9]+", "-", p["title"].lower()).strip("-")[:80],
            "title": p["title"],
            "category": cat,
            "subcategory": p.get("ptype") or "General",
            "price": p["price"],
            "compareAtPrice": p.get("compare_at"),
            "images": images,
            "specs": p.get("specs", {}),
            "description": p.get("description", p["title"]),
            "features": p.get("features", ["Aquarium safe"]),
            "rating": 0,
            "reviews": 0,
            "store": p.get("store", ""),
            "featured": pid in featured_ids,
        })
        print(f"  {pid}: {p['title'][:50]} [{cat}]")

    # === 5. SAVE JSON ===
    output_file = DATA_DIR / "all_products.json"
    output_file.write_text(json.dumps(final, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\n{'='*70}")
    print(f"Final products: {len(final)}")
    print(f"Data: {output_file}")
    cat_final = {}
    for p in final:
        cat_final[p["category"]] = cat_final.get(p["category"], 0) + 1
    print("\nBy category:")
    for k, v in sorted(cat_final.items()):
        print(f"  {k}: {v}")
    stores = {}
    for p in final:
        stores[p.get("store", "")] = stores.get(p.get("store", ""), 0) + 1
    print("\nBy store:")
    for k, v in sorted(stores.items()):
        print(f"  {k}: {v}")
    print(f"\n{'='*70}")
    print("Done! Run gen_final_ts.py next.")

if __name__ == "__main__":
    main()
