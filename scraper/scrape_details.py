#!/usr/bin/env python3
"""
Scrape product details (features, description, specs, extra images) from Amazon.
Reads data/products.json, updates in-place.
"""
import json, time, re, urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright

DATA_DIR = Path(__file__).parent.parent / "data"
OUTPUT_DIR = Path(__file__).parent.parent / "public" / "images" / "products"

def download_image(url, filepath):
    try:
        req = urllib.request.Request(url, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Accept': 'image/*,*/*',
        })
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = resp.read()
            if len(data) < 3000:
                return False
            with open(filepath, 'wb') as f:
                f.write(data)
            return True
    except:
        return False

def scrape_details(page, asin, pid):
    """Scrape product detail page."""
    d = {"features": [], "description": "", "specs": {}, "images": []}
    if not asin:
        return d
    try:
        page.goto(f"https://www.amazon.com/dp/{asin}", timeout=30000, wait_until="domcontentloaded")
        time.sleep(3)
        content = page.content()
        if "captcha" in content.lower():
            print(f"    CAPTCHA on {asin}, skip")
            return d

        # Features
        for el in page.query_selector_all('#feature-bullets li span.a-list-item'):
            t = el.inner_text().strip()
            if t and len(t) > 5 and "Make sure this fits" not in t:
                d["features"].append(t[:200])

        # Description
        desc_el = page.query_selector('#productDescription')
        if desc_el:
            d["description"] = desc_el.inner_text().strip()[:500]
        if not d["description"]:
            desc_el = page.query_selector('#aplus_feature_div')
            if desc_el:
                d["description"] = desc_el.inner_text().strip()[:500]

        # Specs
        for row in page.query_selector_all('#productDetails_techSpec_section_1 tr, #productDetails_detailBullets_sections1 tr'):
            th = row.query_selector('th')
            td = row.query_selector('td')
            if th and td:
                k = th.inner_text().strip()
                v = td.inner_text().strip()
                if k and v and len(k) < 40:
                    d["specs"][k] = v[:100]

        # Also try detail bullets
        if not d["specs"]:
            for li in page.query_selector_all('#detailBullets_feature_div li'):
                txt = li.inner_text().strip()
                if ':' in txt and len(txt) < 150:
                    parts = txt.split(':', 1)
                    d["specs"][parts[0].strip()[:40]] = parts[1].strip()[:100]

        # Additional images
        seen = set()
        for img in page.query_selector_all('#altImages img, #imageBlock img, #imgTagWrapperId img'):
            src = img.get_attribute('src') or ''
            if src.startswith('http') and 'data:' not in src and src not in seen:
                hi = re.sub(r'\._AC_\w+\.', '._AC_SL1500_.', src)
                d["images"].append(hi)
                seen.add(src)
                if len(d["images"]) >= 3:
                    break

    except Exception as e:
        print(f"    Detail err for {asin}: {e}")
    return d

# Fallback: generate features based on title + category
CATEGORY_FEATURES = {
    "precision-tools": [
        "Precision-engineered for clean cuts",
        "Ergonomic grip for comfortable use",
        "Premium stainless steel construction",
        "Ideal for model kits and hobby projects",
    ],
    "painting": [
        "Professional-grade quality",
        "Smooth, consistent application",
        "Compatible with all model types",
        "Non-toxic, water-based formula",
    ],
    "workspace": [
        "Durable construction for daily use",
        "Compact, space-saving design",
        "Non-slip base for stability",
        "Perfect for hobby and craft workspaces",
    ],
    "storage": [
        "Crystal-clear acrylic construction",
        "Dust-proof protection",
        "Stackable design",
        "Perfect for collectibles and models",
    ],
    "display": [
        "Premium acrylic construction",
        "Crystal-clear visibility",
        "UV-resistant material",
        "Perfect for collectibles and model kits",
    ],
}

def gen_fallback(product):
    cat = product["category"]
    feats = CATEGORY_FEATURES.get(cat, CATEGORY_FEATURES["precision-tools"])
    title = product["title"]
    return {
        "features": feats[:4],
        "description": f"{title}. A premium quality product for model builders and hobby enthusiasts. Designed for precision and durability.",
        "specs": {
            "Brand": title.split()[0] if title else "Generic",
            "Category": cat.replace("-", " ").title(),
        },
    }

def main():
    # Load existing data
    with open(DATA_DIR / "products.json", 'r', encoding='utf-8') as f:
        data = json.load(f)

    products = data["products"]
    print(f"Loaded {len(products)} products")

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            args=['--no-sandbox', '--disable-blink-features=AutomationControlled']
        )
        context = browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36',
            locale='en-US',
        )
        page = context.new_page()

        scraped = 0
        fallback = 0

        for i, prod in enumerate(products):
            # Skip if already has features
            if prod.get("features") and len(prod["features"]) > 0:
                continue

            print(f"\n[{i+1}/{len(products)}] {prod['id']} - {prod['title'][:50]}...")

            # Try to re-download missing main image
            img_path = OUTPUT_DIR / f"{prod['id']}_0.jpg"
            if not img_path.exists() and prod.get("asin"):
                # Try to get image from search
                print(f"  Missing main image, trying search...")
                try:
                    page.goto(f"https://www.amazon.com/s?k={prod['asin']}", timeout=20000, wait_until="domcontentloaded")
                    time.sleep(2)
                    img_el = page.query_selector('img.s-image')
                    if img_el:
                        img_url = img_el.get_attribute('src')
                        if img_url and img_url.startswith('http'):
                            if download_image(img_url, img_path):
                                print(f"  Re-downloaded main image")
                except:
                    pass

            # Scrape details
            det = scrape_details(page, prod.get("asin", ""), prod["id"])

            if det["features"]:
                prod["features"] = det["features"][:6]
                prod["description"] = det["description"]
                prod["specs"] = det["specs"]
                scraped += 1
                print(f"  Scraped: {len(det['features'])} features, {len(det['specs'])} specs")

                # Download extra images
                for idx, img_url in enumerate(det["images"][:2]):
                    extra_path = OUTPUT_DIR / f"{prod['id']}_{idx+1}.jpg"
                    if download_image(img_url, extra_path):
                        if f"/images/products/{prod['id']}_{idx+1}.jpg" not in prod["images"]:
                            prod["images"].append(f"/images/products/{prod['id']}_{idx+1}.jpg")
                        print(f"  Extra img: {prod['id']}_{idx+1}")
            else:
                fb = gen_fallback(prod)
                prod["features"] = fb["features"]
                prod["description"] = fb["description"]
                prod["specs"] = fb["specs"]
                fallback += 1
                print(f"  Fallback generated")

            time.sleep(1.5)

        browser.close()

    # Save updated data
    with open(DATA_DIR / "products.json", 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"\n{'='*60}")
    print(f"Done! Scraped: {scraped}, Fallback: {fallback}")
    print(f"{'='*60}")

if __name__ == "__main__":
    main()
