#!/usr/bin/env python3
"""
Fix low-quality product images by re-scraping from Amazon.
Targets images that are TINY (<5KB), LOW_RES (<200px), or NON_SQUARE.
Downloads hi-res images from product detail pages.
Also crops to square 600x600.
"""
import json, time, re, urllib.request
from pathlib import Path
from PIL import Image, ImageOps
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).parent.parent
DATA = json.loads((ROOT / "data" / "products.json").read_text(encoding="utf-8"))
IMG_DIR = ROOT / "public" / "images" / "products"

# Identify problematic images
def check_image(filepath):
    """Returns (issue, width, height, size_kb) or None if OK."""
    if not filepath.exists():
        return ("MISSING", 0, 0, 0)
    try:
        img = Image.open(filepath)
        w, h = img.size
        kb = filepath.stat().st_size / 1024
        if kb < 5:
            return ("TINY", w, h, kb)
        if w < 200 or h < 200:
            return ("LOW_RES", w, h, kb)
        if abs(w - h) > 80:
            return ("NON_SQUARE", w, h, kb)
        return None
    except:
        return ("CORRUPT", 0, 0, 0)

# Find all problematic products
problem_products = []
for p in DATA["products"]:
    img_path = IMG_DIR / f"{p['id']}_0.jpg"
    issue = check_image(img_path)
    if issue:
        problem_products.append((p, issue))
        print(f"  {issue[0]}: {p['id']} {issue[1]}x{issue[2]} {issue[3]:.1f}KB - {p['title'][:50]}")

print(f"\nTotal problematic images: {len(problem_products)}")

def download_image(url, filepath):
    try:
        req = urllib.request.Request(url, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Accept': 'image/*,*/*',
        })
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = resp.read()
            if len(data) < 5000:
                return False
            with open(filepath, 'wb') as f:
                f.write(data)
            return True
    except:
        return False

def crop_to_square(filepath, size=600):
    """Crop image to square and resize."""
    try:
        img = Image.open(filepath)
        img = ImageOps.exif_transpose(img)
        w, h = img.size
        # Crop to square (center)
        min_dim = min(w, h)
        left = (w - min_dim) // 2
        top = (h - min_dim) // 2
        img = img.crop((left, top, left + min_dim, top + min_dim))
        # Resize to 600x600
        if min_dim != size:
            img = img.resize((size, size), Image.LANCZOS)
        # Convert to RGB if needed
        if img.mode in ('RGBA', 'P'):
            img = img.convert('RGB')
        img.save(filepath, 'JPEG', quality=85)
        return True
    except Exception as e:
        print(f"    Crop error: {e}")
        return False

def search_and_get_hires(page, product):
    """Search Amazon for product, visit detail page, get hi-res image."""
    title = product['title'][:80]
    query = title.replace(' ', '+')
    
    try:
        # Search
        page.goto(f"https://www.amazon.com/s?k={query}", timeout=30000, wait_until="domcontentloaded")
        time.sleep(2)
        
        content = page.content()
        if "captcha" in content.lower():
            print(f"    CAPTCHA, waiting 15s...")
            time.sleep(15)
            page.reload(timeout=30000)
            time.sleep(3)
            content = page.content()
            if "captcha" in content.lower():
                return None, None
        
        # Get first result's ASIN and image
        items = page.query_selector_all('[data-component-type="s-search-result"]')
        if not items:
            return None, None
        
        # Try to find matching product by title similarity
        best_asin = None
        best_img = None
        prod_title_lower = product['title'].lower()[:40]
        
        for item in items[:5]:
            title_el = item.query_selector('h2 a span') or item.query_selector('h2 span')
            if not title_el:
                continue
            result_title = title_el.inner_text().strip().lower()[:40]
            
            # Check if titles are similar
            if prod_title_lower[:20] in result_title or result_title[:20] in prod_title_lower:
                link_el = item.query_selector('h2 a')
                if link_el:
                    href = link_el.get_attribute('href') or ''
                    asin_match = re.search(r'/dp/([A-Z0-9]{10})', href)
                    if asin_match:
                        best_asin = asin_match.group(1)
                        
                        img_el = item.query_selector('img.s-image')
                        if img_el:
                            best_img = img_el.get_attribute('src')
                        break
        
        # If no match, use first result
        if not best_asin and items:
            item = items[0]
            link_el = item.query_selector('h2 a')
            if link_el:
                href = link_el.get_attribute('href') or ''
                asin_match = re.search(r'/dp/([A-Z0-9]{10})', href)
                if asin_match:
                    best_asin = asin_match.group(1)
            img_el = item.query_selector('img.s-image')
            if img_el:
                best_img = img_el.get_attribute('src')
        
        if not best_asin:
            return best_img, None
        
        # Visit product page for hi-res image
        time.sleep(1)
        page.goto(f"https://www.amazon.com/dp/{best_asin}", timeout=30000, wait_until="domcontentloaded")
        time.sleep(2)
        
        content = page.content()
        if "captcha" in content.lower():
            print(f"    CAPTCHA on product page")
            return best_img, None
        
        # Try to get hi-res main image
        # Method 1: imageBlock JSON
        hi_res_url = None
        
        # Method 2: imgTagWrapperId
        main_img = page.query_selector('#imgTagWrapperId img') or page.query_selector('#landingImage')
        if main_img:
            # Try data-old-hires attribute
            hi = main_img.get_attribute('data-old-hires')
            if hi and hi.startswith('http'):
                hi_res_url = hi
            else:
                src = main_img.get_attribute('src') or ''
                if src.startswith('http') and 'data:' not in src:
                    hi_res_url = re.sub(r'\._AC_\w+\.', '._AC_SL1500_.', src)
        
        # Method 3: Try to extract from JS
        if not hi_res_url:
            # Look for 'hiRes' in page content
            matches = re.findall(r'"hiRes":"(https://[^"]+)"', content)
            if matches:
                hi_res_url = matches[0]
        
        # Method 4: Try large image from alt images
        if not hi_res_url:
            alt_imgs = page.query_selector_all('#altImages img')
            for img in alt_imgs:
                src = img.get_attribute('src') or ''
                if src.startswith('http') and 'data:' not in src:
                    hi_res_url = re.sub(r'\._AC_\w+\.', '._AC_SL1000_.', src)
                    break
        
        return hi_res_url or best_img, best_asin
        
    except Exception as e:
        print(f"    Search error: {e}")
        return None, None

def main():
    if not problem_products:
        print("All images look good!")
        return
    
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
        
        fixed = 0
        failed = 0
        
        for i, (product, issue) in enumerate(problem_products):
            pid = product['id']
            print(f"\n[{i+1}/{len(problem_products)}] {pid} ({issue[0]} {issue[1]}x{issue[2]}) - {product['title'][:50]}...")
            
            img_path = IMG_DIR / f"{pid}_0.jpg"
            
            # Search and get hi-res image URL
            hi_res_url, asin = search_and_get_hires(page, product)
            
            if hi_res_url and hi_res_url.startswith('http'):
                # Delete old image
                if img_path.exists():
                    img_path.unlink()
                
                # Download new image
                if download_image(hi_res_url, img_path):
                    # Verify quality
                    new_issue = check_image(img_path)
                    if new_issue and new_issue[0] in ("TINY", "LOW_RES", "CORRUPT"):
                        print(f"    Still bad quality: {new_issue}")
                        # Try search result thumbnail as fallback
                        if asin:
                            # Try getting a different image from search
                            pass
                        failed += 1
                    else:
                        # Crop to square
                        crop_to_square(img_path, 600)
                        new_size = img_path.stat().st_size / 1024
                        print(f"    FIXED: {Image.open(img_path).size} {new_size:.1f}KB")
                        fixed += 1
                else:
                    print(f"    Download failed")
                    failed += 1
            else:
                print(f"    No image URL found")
                failed += 1
            
            # Update ASIN in product data
            if asin:
                product['asin'] = asin
            
            time.sleep(2)
        
        browser.close()
    
    # Also crop ALL images to square (even good ones)
    print(f"\nCropping all images to 600x600 square...")
    for p in DATA["products"]:
        img_path = IMG_DIR / f"{p['id']}_0.jpg"
        if img_path.exists():
            try:
                img = Image.open(img_path)
                w, h = img.size
                if abs(w - h) > 10 or w != 600:
                    crop_to_square(img_path, 600)
            except:
                pass
    
    # Save updated data
    with open(ROOT / "data" / "products.json", 'w', encoding='utf-8') as f:
        json.dump(DATA, f, indent=2, ensure_ascii=False)
    
    print(f"\n{'='*60}")
    print(f"Results: {fixed} fixed, {failed} failed")
    print(f"{'='*60}")

if __name__ == "__main__":
    main()
