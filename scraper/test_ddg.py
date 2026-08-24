"""Test DuckDuckGo image search."""
import sys, json, re, requests

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36',
}

q = requests.utils.quote('aquascaping tool kit stainless steel')
url = f'https://html.duckduckgo.com/html/?q={q}'
r = requests.get(url, headers=HEADERS, timeout=15)
print(f'HTML Status: {r.status_code}, Length: {len(r.text)}')
# Try image search
url2 = f'https://duckduckgo.com/?q={q}&iax=images&ia=images'
r2 = requests.get(url2, headers=HEADERS, timeout=15)
print(f'Image Status: {r2.status_code}, Length: {len(r2.text)}')

# Look for vqd token
vqd = re.search(r'vqd=([\d-]+)', r2.text)
print(f'VQD token: {vqd.group(1) if vqd else "NOT FOUND"}')

# Try the DuckDuckGo image API
if vqd:
    api_url = f'https://duckduckgo.com/i.js?q={q}&vqd={vqd.group(1)}&o=json&p=1'
    r3 = requests.get(api_url, headers=HEADERS, timeout=15)
    print(f'API Status: {r3.status_code}')
    try:
        data = r3.json()
        print(f'Results: {len(data.get("results", []))}')
        for img in data.get("results", [])[:5]:
            print(f'  {img.get("image", "N/A")[:100]}')
    except:
        print(f'Not JSON: {r3.text[:500]}')
