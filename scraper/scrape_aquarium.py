#!/usr/bin/env python3
"""
AquaCraft Product Image Scraper v3
Scrapes real product images via Bing/DuckDuckGo with system proxy.
"""
import os, sys, json, time, re, struct
from pathlib import Path
import requests
from bs4 import BeautifulSoup

PROXY = "http://127.0.0.1:7890"
PROXIES = {"http": PROXY, "https": PROXY}

OUTPUT_DIR = Path(__file__).parent.parent / "public" / "images" / "products"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "DNT": "1",
}

PRODUCTS = [
    ("AC-001", "Aquascaping Tool Kit 3 Piece", "aquascaping tool kit 3 piece set stainless steel"),
    ("AC-002", "Aquascaping Tool Kit 5 Piece", "aquascaping tool kit 5 piece set"),
    ("AC-003", "Curved Planting Tweezers 10 Inch", "aquarium curved planting tweezers long"),
    ("AC-004", "Straight Planting Tweezers 12 Inch", "aquarium straight tweezers planting"),
    ("AC-005", "Curved Aquascaping Scissors 10 Inch", "aquarium curved scissors aquascaping"),
    ("AC-006", "Wave Blade Aquascaping Scissors", "wave blade aquascaping scissors curved"),
    ("AC-007", "Aquascaping Sand Flattener Tool", "aquascaping sand flattener leveling tool"),
    ("AC-008", "Aquascaping Spatula Tool", "aquascaping spatula substrate tool"),
    ("AC-009", "Aquascaping Substrate Rake", "aquarium substrate rake planting tool"),
    ("AC-010", "Planting Tweezers Set 3 Sizes", "aquarium planting tweezers set multiple sizes"),
    ("AC-011", "Precision Trimming Scissors Short", "nano aquarium scissors precision trimming"),
    ("AC-012", "Long Reach Planting Tweezers 15 Inch", "extra long aquarium tweezers 15 inch"),
    ("AC-013", "Spring Loaded Planting Tweezers", "spring loaded aquarium tweezers planting"),
    ("AC-014", "Aquascaping Tool Kit Deluxe 7 Piece", "professional aquascaping tool kit 7 piece"),
    ("AC-015", "Wavy Trimming Scissors 12 Inch", "wavy trimming scissors aquarium aquascaping"),
    ("AC-016", "Straight Aquascaping Scissors 10 Inch", "straight aquarium scissors trimming"),
    ("AC-017", "Mini Aquascaping Tool Set Nano", "nano aquarium tool set mini aquascaping"),
    ("AC-018", "Curved Planting Tweezers 8 Inch", "curved tweezers aquarium 8 inch planting"),
    ("AC-019", "Double Ended Aquascaping Spatula", "aquascaping spatula double ended tool"),
    ("AC-020", "Professional Aquascaping Kit Pro", "professional aquascaping tools kit case"),
    ("AC-021", "Magnetic Aquarium Glass Cleaner Medium", "magnetic aquarium glass cleaner medium"),
    ("AC-022", "Magnetic Aquarium Glass Cleaner Large", "magnetic aquarium cleaner large size"),
    ("AC-023", "Algae Scraper Blade Cleaner", "aquarium algae scraper blade stainless steel"),
    ("AC-024", "Aquarium Gravel Cleaner Siphon", "aquarium gravel cleaner siphon hose"),
    ("AC-025", "Electric Aquarium Gravel Cleaner", "electric aquarium gravel vacuum cleaner"),
    ("AC-026", "Aquarium Water Changer System", "aquarium water changer system python"),
    ("AC-027", "Premium Fine Mesh Fish Net", "aquarium fish net fine mesh soft"),
    ("AC-028", "Aquarium Algae Brush Set", "aquarium cleaning brush set algae"),
    ("AC-029", "Magnetic Glass Cleaner Nano Tank", "nano magnetic aquarium cleaner small"),
    ("AC-030", "Siphon Starter Bulb", "aquarium siphon starter bulb prime"),
    ("AC-031", "Filter Cleaning Brush Set", "aquarium filter brush cleaning set"),
    ("AC-032", "Long Handle Glass Scraper", "long handle aquarium glass scraper algae"),
    ("AC-033", "Gravel Vacuum Kit", "aquarium gravel vacuum kit siphon"),
    ("AC-034", "Aquarium Cleaning Kit Complete", "aquarium cleaning kit complete set tools"),
    ("AC-035", "Magnetic Cleaner with Scraper Blade", "magnetic aquarium cleaner with scraper blade"),
    ("AC-036", "Premium Fish Net Set 3 Sizes", "aquarium fish net set 3 sizes different"),
    ("AC-037", "Natural Dragon Stone Set", "dragon stone aquarium aquascaping natural"),
    ("AC-038", "Natural Dragon Stone Large", "large dragon stone aquarium aquascaping"),
    ("AC-039", "Spider Wood Small Pieces", "spider wood aquarium small branch"),
    ("AC-040", "Spider Wood Large Feature Piece", "large spider wood aquarium centerpiece"),
    ("AC-041", "Lava Rock Set 10 lbs", "lava rock aquarium stone aquascaping"),
    ("AC-042", "Ceramic Cave Decoration Small", "ceramic cave aquarium decoration small"),
    ("AC-043", "Ceramic Cave Set 3 Pieces", "ceramic cave set aquarium shrimp breeding"),
    ("AC-044", "Moss Attachment Platform", "moss mesh platform aquarium stainless steel"),
    ("AC-045", "Natural Aquascaping Wood Branch", "aquarium wood branch driftwood natural"),
    ("AC-046", "Seiryu Stone Set Premium", "seiryu stone aquarium aquascaping premium"),
    ("AC-047", "Ceramic Pipe Decoration Set", "ceramic pipe aquarium decoration breeding"),
    ("AC-048", "Moss Wall Platform Large", "moss wall mesh platform aquarium large"),
    ("AC-049", "Mountain Stone Set Iwagumi", "iwagumi mountain stone set aquarium"),
    ("AC-050", "Driftwood Feature Piece Extra Large", "extra large driftwood aquarium centerpiece"),
    ("AC-051", "Mini Ceramic Cave Set 5 Pieces", "mini ceramic cave shrimp tank aquarium"),
    ("AC-052", "Hardscape Combo Set Stone Wood", "aquarium hardscape stone wood set combo"),
    ("AC-053", "Aquarium Tool Holder Stand", "aquarium tool holder stand stainless steel"),
    ("AC-054", "Magnetic Tool Bar Aquarium", "magnetic tool bar aquarium rim mount"),
    ("AC-055", "Airtight Fish Food Container", "airtight fish food container storage"),
    ("AC-056", "Aquarium Cable Organizer Clips", "aquarium cable organizer clips suction cup"),
    ("AC-057", "Aquarium Cabinet Organizer", "aquarium cabinet organizer storage drawer"),
    ("AC-058", "Wall Mount Tool Rack", "wall mount tool rack aquarium holder"),
    ("AC-059", "Fish Food Dispenser Container", "fish food dispenser container airtight"),
    ("AC-060", "Cable Management Sleeve 2 Pack", "cable management sleeve aquarium 2 pack"),
    ("AC-061", "Deluxe Tool Stand Rotating", "rotating tool stand aquarium deluxe"),
    ("AC-062", "Fish Food Storage Set 3 Containers", "fish food storage containers set 3"),
    ("AC-063", "Suction Cup Cable Organizer", "suction cup cable organizer aquarium"),
    ("AC-064", "Magnetic Tool Strip Aquarium", "magnetic tool strip aquarium holder"),
    ("AC-065", "Aquarium Drawer Organizer Insert", "drawer organizer insert aquarium accessories"),
    ("AC-066", "Cable Tie Mounting Kit 50 Pack", "cable tie mounting kit aquarium 50 pack"),
    ("AC-067", "Wall Mount Food Container", "wall mount fish food container aquarium"),
    ("AC-068", "Multi Tool Holder Clip Tank Rim", "tank rim tool holder clip aquarium"),
    ("AC-069", "Aquarium Feeding Ring 2 Pack", "aquarium feeding ring pack 2 pack"),
    ("AC-070", "Feeding Tweezers Extra Long", "feeding tweezers aquarium extra long"),
    ("AC-071", "Automatic Fish Feeder", "automatic fish feeder aquarium programmable"),
    ("AC-072", "Clear Feeding Dish Suction Cup", "aquarium feeding dish suction cup clear"),
    ("AC-073", "Worm Feeder Cone", "worm feeder cone aquarium glass"),
    ("AC-074", "Feeding Tweezers Set 2 Sizes", "feeding tweezers set aquarium 2 sizes"),
    ("AC-075", "Fish Food Container Set 3 Pack", "fish food container set 3 pack aquarium"),
    ("AC-076", "Feeding Station Deluxe", "aquarium feeding station deluxe ring"),
    ("AC-077", "Pellet Feeder Spoon", "pellet feeder spoon aquarium fish food"),
    ("AC-078", "Vacuum Food Clip for Veggies", "vegetable clip aquarium fish food holder"),
    ("AC-079", "Vacation Feeding Blocks 7 Day", "vacation feeding block aquarium 7 day"),
    ("AC-080", "Dual Chamber Automatic Feeder", "dual automatic fish feeder chamber"),
    ("AC-081", "Curved Feeding Tweezers", "curved feeding tweezers aquarium fish"),
    ("AC-082", "Breeder Feeder Box", "breeder feeder box aquarium acrylic"),
    ("AC-083", "Fish Food Measure Scoop Set", "fish food measuring scoop set aquarium"),
    ("AC-084", "Feeding Tongs 18 Inch", "long feeding tongs aquarium 18 inch"),
]


def is_valid_image(data):
    if len(data) < 5000:
        return False
    if data[:4] in (b'\xff\xd8\xff\xe0', b'\xff\xd8\xff\xe1', b'\xff\xd8\xff\xe2'):
        return True
    if data[:8] == b'\x89PNG\r\n\x1a\n':
        return True
    if data[:4] == b'RIFF':
        return True
    return False


def get_ext(data):
    if data[:4] in (b'\xff\xd8\xff\xe0', b'\xff\xd8\xff\xe1'):
        return ".jpg"
    if data[:8] == b'\x89PNG\r\n\x1a\n':
        return ".png"
    if data[:4] == b'RIFF':
        return ".webp"
    return ".jpg"


def search_bing(query):
    q = requests.utils.quote(query)
    url = f"https://www.bing.com/images/search?q={q}&form=HDRSC2&first=1"
    try:
        r = requests.get(url, headers=HEADERS, proxies=PROXIES, timeout=20)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, "html.parser")
        urls = set()
        for img in soup.select("img.mimg"):
            for attr in ("src", "data-src"):
                val = img.get(attr)
                if val and val.startswith("http"):
                    urls.add(val)
        for a in soup.select("a[href]"):
            href = a.get("href", "")
            if "imgurl=" in href:
                import urllib.parse as up
                qs = up.parse_qs(up.urlparse(href).query)
                if "imgurl" in qs:
                    urls.add(qs["imgurl"][0])
        return list(urls)[:10]
    except Exception as e:
        print(f"    Bing error: {e}")
        return []


def search_ddg(query):
    q = requests.utils.quote(query)
    url = f"https://duckduckgo.com/?q={q}&iax=images&ia=images"
    try:
        r = requests.get(url, headers=HEADERS, proxies=PROXIES, timeout=20)
        r.raise_for_status()
        vqd = re.search(r'vqd=([\d-]+)', r.text)
        if vqd:
            api_url = f"https://duckduckgo.com/i.js?q={q}&vqd={vqd.group(1)}&o=json&p=1"
            r2 = requests.get(api_url, headers=HEADERS, proxies=PROXIES, timeout=15)
            if r2.status_code == 200:
                data = r2.json()
                return [img["image"] for img in data.get("results", []) if img.get("image")][:10]
        return []
    except Exception as e:
        print(f"    DDG error: {e}")
        return []


def try_all_sources(query):
    urls = []
    urls.extend(search_bing(query))
    urls.extend(search_ddg(query))
    seen = set()
    unique = []
    for u in urls:
        u_clean = u.split("?")[0]
        if u_clean not in seen:
            seen.add(u_clean)
            unique.append(u)
    return unique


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
    except Exception as e:
        return False, filepath


def main():
    print("=" * 60)
    print("AquaCraft Product Image Scraper v3")
    print(f"Proxy: {PROXY}")
    print(f"Products: {len(PRODUCTS)}")
    print(f"Output: {OUTPUT_DIR}\n")

    success = 0
    fallback = 0
    skipped = 0

    for pid, name, query in PRODUCTS:
        existing = list(OUTPUT_DIR.glob(f"{pid}_0.*"))
        if existing:
            ext = existing[0].suffix.lower()
            if ext != ".svg":
                print(f"[SKIP] {pid} — {existing[0].name}")
                skipped += 1
                continue
            else:
                print(f"[RETRY] {pid} — was SVG, retrying...")

        print(f"\n[{pid}] {name}")
        print(f"  Search: \"{query}\"")
        urls = try_all_sources(query)

        downloaded = False
        for i, url in enumerate(urls[:8]):
            url_short = url[:100]
            print(f"  Try {i+1}: {url_short}...")
            ok, fp = download_image(url, OUTPUT_DIR / f"{pid}_0.jpg")
            if ok:
                print(f"  OK -> {fp.name}")
                downloaded = True
                success += 1
                break
            time.sleep(0.3)

        if not downloaded:
            fallback += 1
            print(f"  No real image. SVG placeholder kept.")

        time.sleep(0.5)

    print(f"\n{'='*60}")
    print(f"Results: {success} downloaded, {fallback} fallback, {skipped} skipped")
    print(f"{'='*60}")


if __name__ == "__main__":
    main()
