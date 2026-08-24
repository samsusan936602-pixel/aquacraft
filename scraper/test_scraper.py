"""Quick test of scraper with proxy."""
import sys, json, re, time, requests
from bs4 import BeautifulSoup

PROXY = "http://127.0.0.1:7890"
PROXIES = {"http": PROXY, "https": PROXY}
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
}

q = requests.utils.quote("aquascaping tool kit stainless steel")
url = f"https://www.bing.com/images/search?q={q}&form=HDRSC2&first=1"
print(f"Fetching Bing...")
r = requests.get(url, headers=HEADERS, proxies=PROXIES, timeout=20)
print(f"Status: {r.status_code}, Length: {len(r.text)}")

soup = BeautifulSoup(r.text, "html.parser")
urls = set()
for img in soup.select("img.mimg"):
    for attr in ("src", "data-src"):
        val = img.get(attr)
        if val and val.startswith("http"):
            urls.add(val)
            print(f"  Found: {val[:100]}")

for a in soup.select("a[href]"):
    href = a.get("href", "")
    if "imgurl=" in href:
        import urllib.parse as up
        qs = up.parse_qs(up.urlparse(href).query)
        if "imgurl" in qs:
            urls.add(qs["imgurl"][0])
            print(f"  Link: {qs['imgurl'][0][:100]}")

print(f"\nTotal unique URLs: {len(urls)}")

# Test downloading one
if urls:
    test_url = list(urls)[0]
    print(f"\nDownloading: {test_url[:100]}")
    r2 = requests.get(test_url, headers=HEADERS, proxies=PROXIES, timeout=15)
    print(f"Download status: {r2.status_code}, Size: {len(r2.content)} bytes")
