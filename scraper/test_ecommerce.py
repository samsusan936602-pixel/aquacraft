"""Test scraping Amazon and AliExpress for aquarium products."""
import requests
from bs4 import BeautifulSoup
import json, re

PROXY = "http://127.0.0.1:7890"
PROXIES = {"http": PROXY, "https": PROXY}

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
    "DNT": "1",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
}

def test_amazon_search(query):
    """Test Amazon product search."""
    url = f"https://www.amazon.com/s?k={requests.utils.quote(query)}"
    print(f"\n=== Amazon Search: '{query}' ===")
    try:
        r = requests.get(url, headers=HEADERS, proxies=PROXIES, timeout=20)
        print(f"Status: {r.status_code}, Length: {len(r.text)}")
        
        # Check for CAPTCHA
        if "captcha" in r.text.lower() or "Type the characters you see in this image" in r.text:
            print("CAPTCHA detected!")
            return []
        
        soup = BeautifulSoup(r.text, "html.parser")
        results = []
        
        # Amazon search result items
        items = soup.select('[data-component-type="s-search-result"]')
        print(f"Found {len(items)} search results")
        
        for item in items[:5]:
            title_el = item.select_one('h2 a span') or item.select_one('h2 span')
            title = title_el.get_text(strip=True) if title_el else "N/A"
            
            price_whole = item.select_one('.a-price .a-offscreen')
            price = price_whole.get_text(strip=True) if price_whole else "N/A"
            
            rating_el = item.select_one('i.a-icon-star-small span') or item.select_one('i.a-icon-star span')
            rating = rating_el.get_text(strip=True) if rating_el else "N/A"
            
            img_el = item.select_one('img.s-image')
            img_url = img_el.get('src', '') if img_el else ''
            
            link_el = item.select_one('h2 a')
            link = "https://www.amazon.com" + link_el.get('href', '') if link_el else ''
            
            results.append({
                "title": title[:120],
                "price": price,
                "rating": rating,
                "image": img_url[:150],
                "link": link[:100],
            })
            print(f"  - {title[:80]}")
            print(f"    Price: {price}, Rating: {rating}")
            print(f"    Image: {img_url[:100]}")
        
        return results
    except Exception as e:
        print(f"Error: {e}")
        return []

def test_aliexpress_search(query):
    """Test AliExpress product search."""
    url = f"https://www.aliexpress.com/wholesale?SearchText={requests.utils.quote(query)}"
    print(f"\n=== AliExpress Search: '{query}' ===")
    try:
        r = requests.get(url, headers=HEADERS, proxies=PROXIES, timeout=20)
        print(f"Status: {r.status_code}, Length: {len(r.text)}")
        
        soup = BeautifulSoup(r.text, "html.parser")
        
        # Try to find product cards
        items = soup.select('[data-product-id]') or soup.select('.product-card') or soup.select('.JIIxQ')
        print(f"Found {len(items)} product cards")
        
        # Also try regex for JSON data
        json_matches = re.findall(r'"title":"([^"]{10,200})"', r.text)
        print(f"Found {len(json_matches)} title matches in JSON")
        for t in json_matches[:5]:
            print(f"  - {t[:100]}")
        
        price_matches = re.findall(r'"price":"?\$?([\d.]+)"?', r.text)
        print(f"Found {len(price_matches)} price matches")
        for p in price_matches[:5]:
            print(f"  - ${p}")
            
        return []
    except Exception as e:
        print(f"Error: {e}")
        return []

# Test with different product types
queries = [
    "aquascaping tool kit stainless steel",
    "magnetic aquarium glass cleaner",
    "dragon stone aquarium",
    "automatic fish feeder",
]

for q in queries[:2]:
    test_amazon_search(q)
    test_aliexpress_search(q)
