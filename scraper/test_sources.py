#!/usr/bin/env python3
"""Test AliExpress and Shopify store APIs for aquarium product data."""
import requests, json, re

PROXY = "http://127.0.0.1:7890"
PROXIES = {"http": PROXY, "https": PROXY}
H = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36",
    "Accept": "application/json, text/html, */*",
}

print("=== Testing Shopify Stores ===\n")

# Aquarium/aquascaping related Shopify stores
shopify_stores = [
    "buceplant.com",
    "aquaticarts.com",
    "aquariumcoop.com",
    "shop.aquatic-eclipse.com",
    "glasgarten.com",
    "aquaplanted.com",
    "theaquariumadventure.com",
    "shrimpybusiness.com",
    "flipaquatics.com",
    "aquaticmotiv.com",
    "mustafaquatics.com",
    "brendenbasement.com",
]

working_stores = []

for store in shopify_stores:
    url = f"https://{store}/products.json?limit=5"
    try:
        r = requests.get(url, headers=H, proxies=PROXIES, timeout=15)
        if r.status_code == 200:
            data = r.json()
            count = len(data.get("products", []))
            if count > 0:
                p = data["products"][0]
                title = p.get("title", "N/A")[:60]
                price = ""
                if p.get("variants") and p["variants"][0].get("price"):
                    price = p["variants"][0]["price"]
                img = ""
                if p.get("images") and p["images"][0].get("src"):
                    img = p["images"][0]["src"][:80]
                print(f"  OK {store}: {count} products")
                print(f"    Sample: {title} | ${price}")
                print(f"    Image: {img}")
                working_stores.append(store)
            else:
                print(f"  EMPTY {store}: 0 products")
        else:
            print(f"  HTTP {r.status_code} {store}")
    except Exception as e:
        err = str(e)[:80]
        print(f"  ERR {store}: {err}")

print(f"\nWorking Shopify stores: {len(working_stores)}")
for s in working_stores:
    print(f"  - {s}")

print("\n=== Testing AliExpress ===\n")

# Test AliExpress search API
try:
    url = "https://www.aliexpress.com/wholesale?SearchText=aquascaping+tools"
    r = requests.get(url, headers=H, proxies=PROXIES, timeout=20)
    print(f"AliExpress HTML: status={r.status_code}, len={len(r.text)}")
    
    # Try to find product data in the HTML
    # Look for window.__INITIAL_DATA__ or similar
    json_match = re.search(r'window\.__INITIAL_DATA__\s*=\s*({.*?});', r.text, re.DOTALL)
    if json_match:
        print("  Found __INITIAL_DATA__")
        data = json.loads(json_match.group(1))
        print(f"  Keys: {list(data.keys())[:10]}")
    else:
        print("  No __INITIAL_DATA__ found")
    
    # Try regex for product titles and prices
    titles = re.findall(r'"title":"([^"]{10,150})"', r.text)
    prices = re.findall(r'"price":"?([\d.]+)"?', r.text)
    images = re.findall(r'"image":\s*"(//[^"]+)"', r.text)
    
    print(f"  Titles found: {len(titles)}")
    for t in titles[:3]:
        print(f"    - {t[:80]}")
    print(f"  Prices found: {len(prices)}")
    for p in prices[:3]:
        print(f"    - ${p}")
    print(f"  Images found: {len(images)}")
    for i in images[:3]:
        print(f"    - https:{i[:80]}")

except Exception as e:
    print(f"AliExpress error: {e}")

# Also test AliExpress search API endpoint
try:
    api_url = "https://www.aliexpress.com/aer-api/v2/list?keyword=aquascaping+tools&limit=5"
    r2 = requests.get(api_url, headers=H, proxies=PROXIES, timeout=15)
    print(f"\nAliExpress API: status={r2.status_code}, len={len(r2.text)}")
    if r2.status_code == 200:
        try:
            d = r2.json()
            print(f"  Response keys: {list(d.keys())[:10]}")
        except:
            print(f"  Not JSON: {r2.text[:200]}")
except Exception as e:
    print(f"AliExpress API error: {str(e)[:100]}")
