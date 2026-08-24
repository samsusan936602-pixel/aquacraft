#!/usr/bin/env python3
"""Generate products.ts from all_products.json. Real products only."""
import json, re
from pathlib import Path

DATA_FILE = Path(__file__).parent.parent / "data" / "all_products.json"
OUTPUT = Path(__file__).parent.parent / "src" / "lib" / "data" / "products.ts"
IMG_DIR = Path(__file__).parent.parent / "public" / "images" / "products"

with open(DATA_FILE, "r", encoding="utf-8") as f:
    products = json.load(f)

def check_img(pid, idx):
    for ext in [".jpg", ".png", ".webp"]:
        if (IMG_DIR / f"{pid}_{idx}{ext}").exists():
            return ext
    return None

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

count = 0
for p in products:
    pid = p["id"]
    ext0 = check_img(pid, 0)
    if not ext0:
        continue

    title = p["title"].replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")[:200]
    slug = p["slug"].replace('"', '\\"')[:80]
    cat = p["category"]
    sub = (p.get("subcategory") or "General").replace('"', '\\"')[:50]
    price = p["price"]
    compare = p.get("compareAtPrice")
    desc = (p.get("description") or title).replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")[:500]

    imgs = [f"/images/products/{pid}_0{ext0}"]
    ext1 = check_img(pid, 1)
    if ext1:
        imgs.append(f"/images/products/{pid}_1{ext1}")
    imgs_str = ", ".join(['"' + i + '"' for i in imgs])

    specs = p.get("specs", {})
    spec_entries = ", ".join([f'{k}: "{str(v).replace(chr(34), "")[:60]}"' for k, v in specs.items()])

    features = p.get("features", ["Aquarium safe", "Quality construction"])
    feat_str = ", ".join(['"' + f.replace("\\", "\\\\").replace('"', '\\"')[:100] + '"' for f in features[:6]])

    featured = p.get("featured", False)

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
    count += 1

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
print(f"Generated {OUTPUT}")
print(f"Products in TS: {count}")
