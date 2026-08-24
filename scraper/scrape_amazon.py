#!/usr/bin/env python3
"""
ModelForge Amazon Product Scraper v2
Uses Playwright to scrape real product data from Amazon search results.
"""
import json, time, re, urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright

OUTPUT_DIR = Path(__file__).parent.parent / "public" / "images" / "products"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
DATA_DIR = Path(__file__).parent.parent / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

CATEGORIES = [
    {
        "slug": "precision-tools",
        "title": "Precision Tools",
        "description": "Premium nippers, cutters, tweezers, and blades for clean parts separation and detailing.",
        "subcategories": ["Nippers & Cutters", "Tweezers", "Blades & Knives", "Sanding & Filing", "Tool Kits"],
        "queries": [
            "gunpla nipper cutter single edge",
            "model building nipper plastic cutter",
            "tweezers model building fine tip",
            "hobby knife precision cutter model",
            "model sanding stick file fine",
            "panel line scriber model tool",
            "precision tweezer set hobby",
            "cutting mat hobby model A4",
            "model building tool kit set",
            "glass file nail sander model",
            "craft knife precision hobby",
            "sprue cutter plastic model",
            "fine tip tweezer stainless steel hobby",
            "sanding sponge set model kit",
            "diamond file model hobby",
            "magnetic parts tray hobby model",
            "pin vise drill set model",
            "entry level nipper model kit beginner",
            "double sided tape model hobby",
            "masking tape hobby model fine",
        ],
    },
    {
        "slug": "painting",
        "title": "Painting Supplies",
        "description": "Airbrushes, paints, palettes, and finishes for professional-grade model painting.",
        "subcategories": ["Airbrushes", "Paints", "Brushes", "Palettes & Mixing", "Finishing & Weathering"],
        "queries": [
            "airbrush model painting kit compressor",
            "gundam marker ink set",
            "acrylic model paint set 12 colors",
            "paint brush set model detailing fine",
            "airbrush cleaning pot holder",
            "model paint palette mixing dish",
            "top coat matte spray model",
            "weathering paint set model",
            "airbrush nozzle cleaning kit",
            "enamel paint set model hobby",
            "gundam marker metallic set",
            "paint thinner airbrush cleaner",
            "weathering powder pigment set",
            "panel wash enamel model",
            "airbrush holder stand dual",
            "fine detail paint brush micro",
            "spray can topcoat model clear",
            "metallic paint set model chrome",
            "masking tape model painting fine",
            "airbrush paint cup set",
        ],
    },
    {
        "slug": "workspace",
        "title": "Workspace",
        "description": "Cutting mats, organizers, lighting, and accessories for an efficient build station.",
        "subcategories": ["Cutting Mats", "Lighting", "Organization", "Parts Trays", "Accessories"],
        "queries": [
            "cutting mat A3 self healing hobby",
            "LED desk lamp magnifier model",
            "parts organizer box compartment hobby",
            "silicone parts tray model",
            "magnetic building board model",
            "desk lamp LED adjustable model",
            "hobby tool organizer stand",
            "cutting mat A4 double side",
            "magnifying glass with light desk",
            "small parts storage container",
            "silicone work mat hobby",
            "LED strip light desk workspace",
            "parts tray magnetic hobby",
            "cutting mat transparent grid",
            "tool rack holder desktop hobby",
            "swing arm desk lamp LED",
            "storage drawer unit small parts",
            "silicone parts cup tray",
            "anti static mat hobby workspace",
            "desk organizer hobby tools",
        ],
    },
    {
        "slug": "storage",
        "title": "Storage & Cases",
        "description": "Protective cases, organizers, and containers to keep your builds and parts safe.",
        "subcategories": ["Model Cases", "Parts Organizers", "Paint Racks", "Travel Cases", "Accessory Storage"],
        "queries": [
            "model display case acrylic clear",
            "parts storage box adjustable dividers",
            "paint rack organizer acrylic model",
            "model kit storage box carrying",
            "small parts cabinet organizer",
            "acrylic display case gundam model",
            "paint bottle storage rack",
            "tool storage case hobby portable",
            "model display shelf wall mount",
            "drawer organizer insert hobby",
            "clear plastic storage box model",
            "dustproof display case model kit",
            "paint rack wall mount hobby",
            "portable hobby tool case bag",
            "stackable storage bins small parts",
            "acrylic model stand display",
            "magnetic parts box storage",
            "model kit display cabinet",
            "hobby parts organizer tackle box",
            "spinning paint rack organizer",
        ],
    },
    {
        "slug": "display",
        "title": "Display",
        "description": "Showcase your completed builds with premium display cases, stands, and lighting.",
        "subcategories": ["Display Cases", "Stands & Bases", "Lighting", "Action Bases", "Accessories"],
        "queries": [
            "acrylic display case model kit clear",
            "model display stand base clear",
            "LED display base model kit",
            "action base gundam stand",
            "display case with LED light",
            "rotating display stand model",
            "clear display box dustproof",
            "model stand armature action",
            "display riser shelf acrylic",
            "LED base light model display",
            "gundam action base set",
            "acrylic display case with light",
            "model kit display shelf",
            "transparent display stand figure",
            "display case showcase collectible",
            "magnetic display base model",
            "rotating turntable display",
            "wall mount display shelf model",
            "clear cube display case",
            "adjustable model stand poseable",
        ],
    },
]

def slugify(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s-]', '', text)
    text = re.sub(r'\s+', '-', text.strip())
    text = re.sub(r'-+', '-', text)
    return text[:80]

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
    except Exception as e:
        print(f"    DL err: {e}")
        return False

def scrape_search(page, query, max_results=5):
    url = f"https://www.amazon.com/s?k={query.replace(' ', '+')}&s=review-rank"
    products = []
    try:
        page.goto(url, timeout=30000, wait_until="domcontentloaded")
        time.sleep(2)

        content = page.content()
        if "captcha" in content.lower() or "Type the characters" in content:
            print("  CAPTCHA! waiting 15s...")
            time.sleep(15)
            page.reload(timeout=30000)
            time.sleep(3)
            content = page.content()
            if "captcha" in content.lower():
                print("  CAPTCHA persists, skip")
                return []

        items = page.query_selector_all('[data-component-type="s-search-result"]')
        print(f"  Found {len(items)} results")

        for item in items:
            if len(products) >= max_results:
                break
            try:
                title_el = item.query_selector('h2 a span') or item.query_selector('h2 span')
                title = title_el.inner_text().strip() if title_el else ""
                if not title or len(title) < 10:
                    continue

                price_el = item.query_selector('.a-price .a-offscreen')
                price_text = price_el.inner_text().strip() if price_el else ""
                price = 0.0
                if price_text:
                    m = re.search(r'\$(\d+\.?\d*)', price_text)
                    if m:
                        price = float(m.group(1))
                if price < 3.0:
                    continue

                rating_el = item.query_selector('i.a-icon-star-small span') or item.query_selector('i.a-icon-star span')
                rating_text = rating_el.inner_text().strip() if rating_el else ""
                rating = 0.0
                if rating_text:
                    m = re.search(r'(\d+\.?\d*)', rating_text)
                    if m:
                        rating = float(m.group(1))

                reviews_el = item.query_selector('span.a-size-base.s-underline-text')
                reviews_text = reviews_el.inner_text().strip() if reviews_el else "0"
                reviews = 0
                if reviews_text:
                    m = re.search(r'([\d,]+)', reviews_text)
                    if m:
                        reviews = int(m.group(1).replace(',', ''))

                img_el = item.query_selector('img.s-image')
                img_url = img_el.get_attribute('src') if img_el else ""
                if not img_url or not img_url.startswith('http'):
                    continue

                link_el = item.query_selector('h2 a')
                asin = ""
                if link_el:
                    href = link_el.get_attribute('href') or ""
                    m = re.search(r'/dp/([A-Z0-9]{10})', href)
                    if m:
                        asin = m.group(1)

                badge_el = item.query_selector('.a-badge-text')
                badge = badge_el.inner_text().strip() if badge_el else ""

                products.append({
                    "title": title[:120],
                    "price": round(price, 2),
                    "rating": rating,
                    "reviews": reviews,
                    "image": img_url,
                    "asin": asin,
                    "badge": badge if badge and len(badge) < 30 else "",
                })
            except:
                continue
    except Exception as e:
        print(f"  Search err: {e}")
    return products

def scrape_details(page, asin):
    d = {"features": [], "description": "", "specs": {}, "images": []}
    if not asin:
        return d
    try:
        page.goto(f"https://www.amazon.com/dp/{asin}", timeout=30000, wait_until="domcontentloaded")
        time.sleep(2)
        content = page.content()
        if "captcha" in content.lower():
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
                txt = desc_el.inner_text().strip()
                d["description"] = txt[:500]

        # Specs
        for row in page.query_selector_all('#productDetails_techSpec_section_1 tr, #productDetails_detailBullets_sections1 tr'):
            th = row.query_selector('th')
            td = row.query_selector('td')
            if th and td:
                k = th.inner_text().strip()
                v = td.inner_text().strip()
                if k and v and len(k) < 40:
                    d["specs"][k] = v[:100]

        # Additional images
        seen = set()
        for img in page.query_selector_all('#altImages img, #imageBlock img'):
            src = img.get_attribute('src') or ''
            if src.startswith('http') and 'data:' not in src and src not in seen:
                hi = re.sub(r'\._AC_\w+\.', '._AC_SL1500_.', src)
                d["images"].append(hi)
                seen.add(src)
                if len(d["images"]) >= 3:
                    break
    except Exception as e:
        print(f"    Detail err: {e}")
    return d

def main():
    all_products = []
    pid_counter = 1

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

        print("=" * 70)
        print("ModelForge Amazon Scraper v2")
        print(f"Categories: {len(CATEGORIES)}")
        print("=" * 70)

        for cat in CATEGORIES:
            print(f"\n{'='*50}")
            print(f"Category: {cat['title']} ({cat['slug']})")
            print(f"{'='*50}")

            cat_products = []
            seen_titles = set()

            for qi, query in enumerate(cat['queries']):
                if len(cat_products) >= 20:
                    break
                print(f"\n  [{qi+1}/{len(cat['queries'])}] \"{query}\"")
                results = scrape_search(page, query, max_results=5)

                for r in results:
                    if len(cat_products) >= 20:
                        break
                    tl = r['title'].lower()[:50]
                    if tl in seen_titles:
                        continue
                    seen_titles.add(tl)

                    pid = f"MF-{pid_counter:03d}"
                    pid_counter += 1
                    slug = slugify(r['title'])

                    # Download main image
                    img_path = OUTPUT_DIR / f"{pid}_0.jpg"
                    ok = download_image(r['image'], img_path)
                    status = "OK" if ok else "IMG_FAIL"
                    print(f"    [{status}] {pid} {r['title'][:55]}... ${r['price']}")

                    subcat = cat['subcategories'][min(qi // 4, len(cat['subcategories']) - 1)]

                    product = {
                        "id": pid,
                        "slug": slug,
                        "title": r['title'],
                        "category": cat['slug'],
                        "subcategory": subcat,
                        "price": r['price'],
                        "compareAtPrice": round(r['price'] * 1.25, 2) if r['reviews'] > 50 else None,
                        "images": [f"/images/products/{pid}_0.jpg"],
                        "specs": {},
                        "description": "",
                        "features": [],
                        "rating": r['rating'] if r['rating'] > 0 else 4.0,
                        "reviews": r['reviews'],
                        "badge": r['badge'] if r['badge'] else None,
                        "featured": r['reviews'] > 200 and r['rating'] >= 4.5,
                        "asin": r['asin'],
                    }
                    cat_products.append(product)
                    all_products.append(product)

                time.sleep(1.5)

            # Scrape details for top 8 per category
            print(f"\n  Details for top {min(8, len(cat_products))}...")
            dp = context.new_page()
            for prod in cat_products[:8]:
                if not prod.get('asin'):
                    continue
                det = scrape_details(dp, prod['asin'])
                prod['features'] = det['features'][:6]
                prod['description'] = det['description']
                prod['specs'] = det['specs']
                # Download extra images
                for idx, img_url in enumerate(det['images'][:2]):
                    extra_path = OUTPUT_DIR / f"{prod['id']}_{idx+1}.jpg"
                    if download_image(img_url, extra_path):
                        prod['images'].append(f"/images/products/{prod['id']}_{idx+1}.jpg")
                        print(f"    Extra img: {prod['id']}_{idx+1}")
                time.sleep(1)
            dp.close()

        browser.close()

    # Save JSON
    out = DATA_DIR / "products.json"
    with open(out, 'w', encoding='utf-8') as f:
        json.dump({"categories": CATEGORIES, "products": all_products}, f, indent=2, ensure_ascii=False)

    print(f"\n{'='*70}")
    print(f"Done! {len(all_products)} products scraped")
    print(f"Data: {out}")
    print(f"Images: {OUTPUT_DIR}")
    print(f"{'='*70}")

if __name__ == "__main__":
    main()
