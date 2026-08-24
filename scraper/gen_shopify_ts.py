#!/usr/bin/env python3
"""Generate products.ts from Shopify scraped data. Real products only."""
import json, re
from pathlib import Path

DATA_FILE = Path(__file__).parent.parent / "data" / "shopify_products.json"
OUTPUT = Path(__file__).parent.parent / "src" / "lib" / "data" / "products.ts"
IMG_DIR = Path(__file__).parent.parent / "public" / "images" / "products"

with open(DATA_FILE, "r", encoding="utf-8") as f:
    products = json.load(f)

# Deduplicate by title, limit per category to avoid imbalance
MAX_PER_CAT = 30
cat_counts = {}
seen_titles = set()
filtered = []

for p in products:
    cat = p["category"]
    title_lower = p["title"].lower()
    if title_lower in seen_titles:
        continue
    if cat_counts.get(cat, 0) >= MAX_PER_CAT:
        continue
    seen_titles.add(title_lower)
    cat_counts[cat] = cat_counts.get(cat, 0) + 1
    filtered.append(p)

print(f"Total scraped: {len(products)}")
print(f"After dedup/limit: {len(filtered)}")
for k, v in sorted(cat_counts.items()):
    print(f"  {k}: {v}")

# Featured: pick first product in each category
featured_ids = set()
cat_seen = set()
for p in filtered:
    if p["category"] not in cat_seen:
        featured_ids.add(p["id"])
        cat_seen.add(p["category"])

# Check which image files exist
def check_img(pid, idx):
    for ext in [".jpg", ".png", ".webp"]:
        if (IMG_DIR / f"{pid}_{idx}{ext}").exists():
            return ext
    return None

# Build TS
lines = []
lines.append("export interface Product {")
lines.append("  id: string;")
lines.append("  slug: string;")
lines.append("  title: string;")
lines.append("  category: string;")
lines.append("  subcategory: string;")
lines.append("  price: number;")
lines.append("  compareAtPrice?: number;")
lines.append("  images: string[];")
lines.append("  variants?: string[];")
lines.append("  specs: Record<string, string>;")
lines.append("  description: string;")
lines.append("  features: string[];")
lines.append("  rating: number;")
lines.append("  reviews: number;")
lines.append("  badge?: string;")
lines.append("  featured?: boolean;")
lines.append("}")
lines.append("")
lines.append("export const products: Product[] = [")

for p in filtered:
    pid = p["id"]
    slug = p["slug"]
    title = p["title"].replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")[:200]
    cat = p["category"]
    sub = (p.get("subcategory") or "General").replace('"', '\\"')[:50]
    price = p["price"]
    compare = p.get("compareAtPrice")
    desc = (p.get("description") or title).replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")[:500]
    
    # Check images exist
    ext0 = check_img(pid, 0)
    if not ext0:
        continue  # Skip if no real image
    
    imgs = [f"/images/products/{pid}_0{ext0}"]
    ext1 = check_img(pid, 1)
    if ext1:
        imgs.append(f"/images/products/{pid}_1{ext1}")
    
    imgs_str = ", ".join(['"' + i + '"' for i in imgs])
    
    # Specs
    specs = p.get("specs", {})
    spec_entries = ", ".join([f'{k}: "{str(v).replace(chr(34), "")[:60]}"' for k, v in specs.items()])
    
    # Features
    features = p.get("features", ["Aquarium safe", "Quality construction"])
    feat_str = ", ".join(['"' + f.replace("\\", "\\\\").replace('"', '\\"')[:100] + '"' for f in features[:6]])
    
    featured = pid in featured_ids
    
    entry = '  { '
    entry += f'id: "{pid}", slug: "{slug}", title: "{title}", category: "{cat}", subcategory: "{sub}", price: {price}, '
    if compare and compare > price:
        entry += f'compareAtPrice: {compare}, '
    entry += f'images: [{imgs_str}], '
    entry += f'specs: {{ {spec_entries} }}, '
    entry += f'description: "{desc}", '
    entry += f'features: [{feat_str}], '
    entry += f'rating: {p.get("rating", 0)}, reviews: {p.get("reviews", 0)}, '
    if featured:
        entry += 'featured: true, '
    entry += "},"
    lines.append(entry)

lines.append("];")
lines.append("")
lines.append("export function getProduct(slug: string): Product | undefined {")
lines.append("  return products.find((x) => x.slug === slug);")
lines.append("}")
lines.append("")
lines.append("export function getProductsByCategory(category: string): Product[] {")
lines.append("  return products.filter((x) => x.category === category);")
lines.append("}")
lines.append("")
lines.append("export function getFeaturedProducts(): Product[] {")
lines.append("  return products.filter((x) => x.featured);")
lines.append("}")
lines.append("")
lines.append("export function getRelatedProducts(slug: string, limit: number = 4): Product[] {")
lines.append("  const product = getProduct(slug);")
lines.append("  if (!product) return [];")
lines.append("  return products.filter((x) => x.category === product.category && x.slug !== slug).slice(0, limit);")
lines.append("}")
lines.append("")
lines.append("export function getAllProducts(): Product[] {")
lines.append("  return products;")
lines.append("}")

OUTPUT.write_text("\n".join(lines), encoding="utf-8")
print(f"\nGenerated {OUTPUT}")
print(f"Products in TS: {len(filtered)}")
