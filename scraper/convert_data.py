#!/usr/bin/env python3
"""Convert data/products.json to TypeScript files. No image downloading."""
import json, re
from pathlib import Path

ROOT = Path(__file__).parent.parent
DATA = json.loads((ROOT / "data" / "products.json").read_text(encoding="utf-8"))

def ts_escape(s):
    if s is None:
        return ""
    return str(s).replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n").replace("`", "\\`")

# Generate categories.ts
cats_ts = '''export interface Category {
  slug: string;
  title: string;
  description: string;
  subcategories: string[];
}

export const categories: Category[] = [
'''
for cat in DATA["categories"]:
    subs = ", ".join([f'"{s}"' for s in cat["subcategories"]])
    cats_ts += f'''  {{
    slug: "{cat["slug"]}",
    title: "{ts_escape(cat["title"])}",
    description: "{ts_escape(cat["description"])}",
    subcategories: [{subs}],
  }},
'''
cats_ts += """];

export function getCategory(slug: string): Category | undefined {
  return categories.find((c) => c.slug === slug);
}

export function getAllCategories(): Category[] {
  return categories;
}
"""
(ROOT / "src" / "lib" / "data" / "categories.ts").write_text(cats_ts, encoding="utf-8")
print("categories.ts written")

# Generate products.ts
prods = DATA["products"]
prod_lines = []
for p in prods:
    specs_parts = []
    for k, v in p.get("specs", {}).items():
        specs_parts.append(f'"{ts_escape(k)}": "{ts_escape(v)}"')
    specs_str = "{" + ", ".join(specs_parts) + "}" if specs_parts else "{}"

    features_str = ", ".join([f'"{ts_escape(f)}"' for f in p.get("features", [])])
    images_str = ", ".join([f'"{ts_escape(img)}"' for img in p.get("images", [])])

    compare_price = str(p["compareAtPrice"]) if p.get("compareAtPrice") else "undefined"
    badge = f'"{ts_escape(p["badge"])}"' if p.get("badge") else "undefined"
    featured = "true" if p.get("featured") else "false"

    prod_lines.append(f'''  {{
    id: "{p["id"]}",
    slug: "{ts_escape(p["slug"])}",
    title: "{ts_escape(p["title"])}",
    category: "{p["category"]}",
    subcategory: "{ts_escape(p["subcategory"])}",
    price: {p["price"]},
    compareAtPrice: {compare_price},
    images: [{images_str}],
    specs: {specs_str},
    description: "{ts_escape(p.get("description", ""))}",
    features: [{features_str}],
    rating: {p.get("rating", 4.0)},
    reviews: {p.get("reviews", 0)},
    badge: {badge},
    featured: {featured},
  }}''')

products_ts = """export interface Product {
  id: string;
  slug: string;
  title: string;
  category: string;
  subcategory: string;
  price: number;
  compareAtPrice?: number;
  images: string[];
  variants?: string[];
  specs: Record<string, string>;
  description: string;
  features: string[];
  rating: number;
  reviews: number;
  badge?: string;
  featured?: boolean;
}

export const products: Product[] = [
""" + ",\n".join(prod_lines) + """
];

export function getProduct(slug: string): Product | undefined {
  return products.find((x) => x.slug === slug);
}

export function getProductsByCategory(category: string): Product[] {
  return products.filter((x) => x.category === category);
}

export function getFeaturedProducts(): Product[] {
  return products.filter((x) => x.featured);
}

export function getRelatedProducts(slug: string, limit: number = 4): Product[] {
  const product = getProduct(slug);
  if (!product) return [];
  return products
    .filter((x) => x.category === product.category && x.slug !== slug)
    .slice(0, limit);
}

export function getAllProducts(): Product[] {
  return products;
}
"""
(ROOT / "src" / "lib" / "data" / "products.ts").write_text(products_ts, encoding="utf-8")
print(f"products.ts written ({len(prods)} products)")
print("Done!")
