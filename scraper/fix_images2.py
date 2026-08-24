#!/usr/bin/env python3
"""
Fix remaining bad images using Bing Image Search + Amazon hi-res URL patterns.
Also crops ALL images to square 600x600.
"""
import json, time, re, urllib.request, hashlib
from pathlib import Path
from PIL import Image, ImageOps
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).parent.parent
DATA = json.loads((ROOT / "data" / "products.json").read_text(encoding="utf-8"))
IMG_DIR = ROOT / "public" / "images" / "products"

def check_image(filepath):
    if not filepath.exists():
        return ("MISSING", 0, 0, 0)
    try:
        img = Image.open(filepath)
        w, h = img.size
        kb = filepath.stat().st_size / 1024
        if kb < 5:
            return ("TINY", w, h, kb)
        if w < 250 or h < 250:
            return ("LOW_RES", w, h, kb)
        return None
    except:
        return ("CORRUPT", 0, 0, 0)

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
    try:
        img = Image.open(filepath)
        img = ImageOps.exif_transpose(img)
        w, h = img.size
        min_dim = min(w, h)
        left = (w - min_dim) // 2
        top = (h - min_dim) // 2
        img = img.crop((left, top, left + min_dim, top + min_dim))
        if min_dim != size:
            img = img.resize((size, size), Image.LANCZOS)
        if img.mode in ('RGBA', 'P'):
            img = img.convert('RGB')
        img.save(filepath, 'JPEG', quality=85)
        return True
    except Exception as e:
        print(f"    Crop error: {e}")
        return False

def search_bing_images(page, query, num=5):
    """Search Bing Images and return hi-res image URLs."""
    urls = []
    try:
        q = urllib.request.quote(query)
        page.goto(f"https://www.bing.com/images/search?q={q}&form=HDRSC2&first=1", timeout=20000, wait_until="domcontentloaded")
        time.sleep(2)
        content = page.content()
        
        # Extract image URLs from page source
        # Bing stores original URLs in m属性
        items = page.query_selector_all('a.iusc')
        for item in items[:num]:
            m = item.get_attribute('m')
            if m:
                import json as jmod
                try:
                    mdata = jmod.loads(m)
                    img_url = mdata.get('murl', '')
                    if img_url and img_url.startswith('http'):
                        urls.append(img_url)
                except:
                    pass
        
        # Also try img.mimg src
        if not urls:
            imgs = page.query_selector_all('img.mimg')
            for img in imgs[:num]:
                src = img.get_attribute('src') or img.get_attribute('data-src') or ''
                if src and src.startswith('http'):
                    urls.append(src)
        
    except Exception as e:
        print(f"    Bing error: {e}")
    return urls

def search_amazon_hires(page, product):
    """Search Amazon, visit product page, extract hi-res image."""
    title = product['title'][:80]
    try:
        page.goto(f"https://www.amazon.com/s?k={title.replace(' ', '+')}", timeout=25000, wait_until="domcontentloaded")
        time.sleep(2)
        content = page.content()
        if "captcha" in content.lower():
            return None
        
        items = page.query_selector_all('[data-component-type="s-search-result"]')
        if not items:
            return None
        
        prod_title_lower = product['title'].lower()[:30]
        best_asin = None
        
        for item in items[:5]:
            title_el = item.query_selector('h2 a span') or item.query_selector('h2 span')
            if not title_el:
                continue
            result_title = title_el.inner_text().strip().lower()[:40]
            if prod_title_lower[:20] in result_title or result_title[:20] in prod_title_lower:
                link_el = item.query_selector('h2 a')
                if link_el:
                    href = link_el.get_attribute('href') or ''
                    m = re.search(r'/dp/([A-Z0-9]{10})', href)
                    if m:
                        best_asin = m.group(1)
                        break
        
        if not best_asin:
            # Use first result
            for item in items[:1]:
                link_el = item.query_selector('h2 a')
                if link_el:
                    href = link_el.get_attribute('href') or ''
                    m = re.search(r'/dp/([A-Z0-9]{10})', href)
                    if m:
                        best_asin = m.group(1)
        
        if not best_asin:
            return None
        
        # Visit product page
        time.sleep(1)
        page.goto(f"https://www.amazon.com/dp/{best_asin}", timeout=25000, wait_until="domcontentloaded")
        time.sleep(2)
        content = page.content()
        if "captcha" in content.lower():
            return None
        
        # Try data-old-hires
        main_img = page.query_selector('#imgTagWrapperId img') or page.query_selector('#landingImage')
        if main_img:
            hi = main_img.get_attribute('data-old-hires')
            if hi and hi.startswith('http'):
                return hi
            src = main_img.get_attribute('src') or ''
            if src.startswith('http') and 'data:' not in src and len(src) > 50:
                return re.sub(r'\._AC_\w+\.', '._AC_SL1500_.', src)
        
        # Try hiRes from JS
        matches = re.findall(r'"hiRes":"(https://[^"]+)"', content)
        if matches:
            return matches[0]
        
        # Try large from alt images
        alt_imgs = page.query_selector_all('#altImages img')
        for img in alt_imgs:
            src = img.get_attribute('src') or ''
            if src.startswith('http') and 'data:' not in src:
                return re.sub(r'\._AC_\w+\.', '._AC_SL1000_.', src)
        
    except Exception as e:
        print(f"    Amazon error: {e}")
    return None

def main():
    # Find all problematic products
    problem_products = []
    for p in DATA["products"]:
        img_path = IMG_DIR / f"{p['id']}_0.jpg"
        issue = check_image(img_path)
        if issue:
            problem_products.append((p, issue))
            print(f"  {issue[0]}: {p['id']} {issue[1]}x{issue[2]} {issue[3]:.1f}KB")
    
    print(f"\nProblematic: {len(problem_products)}")
    
    if not problem_products:
        print("All good!")
    else:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(headless=True, args=['--no-sandbox', '--disable-blink-features=AutomationControlled'])
            ctx = browser.new_context(
                viewport={'width': 1920, 'height': 1080},
                user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36',
                locale='en-US',
            )
            page = ctx.new_page()
            bing_page = ctx.new_page()
            
            fixed = 0
            failed = 0
            
            for i, (product, issue) in enumerate(problem_products):
                pid = product['id']
                title_short = product['title'][:55]
                print(f"\n[{i+1}/{len(problem_products)}] {pid} ({issue[0]}) {title_short}...")
                
                img_path = IMG_DIR / f"{pid}_0.jpg"
                img_url = None
                
                # Strategy 1: Amazon hi-res
                print(f"  Trying Amazon...")
                img_url = search_amazon_hires(page, product)
                if img_url:
                    print(f"  Amazon URL: {img_url[:80]}...")
                
                # Strategy 2: Bing Images
                if not img_url:
                    print(f"  Trying Bing Images...")
                    query = product['title'][:60] + " product"
                    bing_urls = search_bing_images(bing_page, query, num=5)
                    if bing_urls:
                        img_url = bing_urls[0]
                        print(f"  Bing URL: {img_url[:80]}...")
                
                # Download
                if img_url and img_url.startswith('http'):
                    if img_path.exists():
                        img_path.unlink()
                    if download_image(img_url, img_path):
                        new_issue = check_image(img_path)
                        if new_issue and new_issue[0] in ("TINY", "LOW_RES", "CORRUPT"):
                            # Try next Bing result
                            print(f"  Still bad ({new_issue[0]}), trying next Bing result...")
                            if 'bing_urls' in dir() and len(bing_urls) > 1:
                                for alt_url in bing_urls[1:4]:
                                    if download_image(alt_url, img_path):
                                        alt_issue = check_image(img_path)
                                        if not alt_issue or alt_issue[0] not in ("TINY", "LOW_RES", "CORRUPT"):
                                            break
                            
                            new_issue2 = check_image(img_path)
                            if new_issue2 and new_issue2[0] in ("TINY", "LOW_RES", "CORRUPT"):
                                print(f"  FAILED: still {new_issue2[0]}")
                                failed += 1
                            else:
                                crop_to_square(img_path, 600)
                                sz = img_path.stat().st_size / 1024
                                print(f"  FIXED via Bing alt: 600x600 {sz:.1f}KB")
                                fixed += 1
                        else:
                            crop_to_square(img_path, 600)
                            sz = img_path.stat().st_size / 1024
                            print(f"  FIXED: 600x600 {sz:.1f}KB")
                            fixed += 1
                    else:
                        print(f"  Download failed")
                        failed += 1
                else:
                    print(f"  No URL found")
                    failed += 1
                
                time.sleep(1.5)
            
            browser.close()
    
    # Final pass: crop ALL images to square 600x600
    print(f"\nFinal pass: cropping all to 600x600...")
    cropped = 0
    for p in DATA["products"]:
        for img_ref in p.get("images", []):
            img_path = IMG_DIR / Path(img_ref).name
            if img_path.exists():
                try:
                    img = Image.open(img_path)
                    w, h = img.size
                    if abs(w - h) > 10 or w != 600:
                        crop_to_square(img_path, 600)
                        cropped += 1
                except:
                    pass
    
    # Verify
    print(f"\nVerification:")
    ok = 0
    bad = 0
    for p in DATA["products"]:
        img_path = IMG_DIR / f"{p['id']}_0.jpg"
        issue = check_image(img_path)
        if issue:
            bad += 1
            print(f"  STILL BAD: {p['id']} {issue[0]} {issue[1]}x{issue[2]}")
        else:
            ok += 1
    
    print(f"\n{'='*60}")
    print(f"Fixed: {fixed}, Failed: {failed}, Cropped: {cropped}")
    print(f"Final: {ok} OK, {bad} bad")
    print(f"{'='*60}")

if __name__ == "__main__":
    main()
