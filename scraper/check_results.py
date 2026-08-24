"""Check Shopify scrape results."""
import json
from pathlib import Path

data_file = Path(__file__).parent.parent / "data" / "shopify_products.json"
img_dir = Path(__file__).parent.parent / "public" / "images" / "products"

if data_file.exists():
    d = json.loads(data_file.read_text(encoding="utf-8"))
    print(f"Products in JSON: {len(d)}")
    cats = {}
    for p in d:
        cats[p["category"]] = cats.get(p["category"], 0) + 1
    print("\nBy category:")
    for k, v in sorted(cats.items()):
        print(f"  {k}: {v}")
    print("\nFirst 15 products:")
    for p in d[:15]:
        print(f"  {p['id']} | ${p['price']} | {p['title'][:60]} | {p['images'][0][-20:]}")
    print(f"\nStores used:")
    stores = set(p.get("store", "") for p in d)
    for s in sorted(stores):
        count = sum(1 for p in d if p.get("store") == s)
        print(f"  {s}: {count}")
else:
    print("No JSON file found")

imgs = list(img_dir.iterdir())
real_imgs = [f for f in imgs if f.suffix in (".jpg", ".webp", ".png")]
print(f"\nImage files: {len(real_imgs)} real, {len(imgs)} total")
exts = {}
for f in imgs:
    exts[f.suffix] = exts.get(f.suffix, 0) + 1
print(f"By extension: {exts}")
