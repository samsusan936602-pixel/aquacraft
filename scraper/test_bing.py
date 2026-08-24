"""Test Bing image search."""
import sys, json, time, re, requests
from bs4 import BeautifulSoup

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.9',
    'DNT': '1',
}

q = requests.utils.quote('aquascaping tool kit stainless steel')
url = f'https://www.bing.com/images/search?q={q}&form=HDRSC2'
r = requests.get(url, headers=HEADERS, timeout=15)
print(f'Status: {r.status_code}, Length: {len(r.text)}')

urls = set()
for m in re.findall(r'https?://[^"\\\']+\.(?:jpg|jpeg|png|webp)[^"\\\',;<>()]*', r.text):
    clean = m.rstrip('\\').rstrip(')').rstrip('(')
    if clean.startswith('http'):
        urls.add(clean)

print(f'Found {len(urls)} image URLs')
for u in list(urls)[:8]:
    print(f'  {u[:120]}')
