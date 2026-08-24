#!/usr/bin/env python3
"""Generate products.ts from Amazon scraped data + fallback defaults."""
import json, re
from pathlib import Path

DATA_FILE = Path(__file__).parent.parent / "data" / "amazon_products.json"
OUTPUT = Path(__file__).parent.parent / "src" / "lib" / "data" / "products.ts"

with open(DATA_FILE, "r", encoding="utf-8") as f:
    amazon = json.load(f)

# Fallback data for products that didn't get Amazon results
FALLBACK = {
    "AC-001": {"title": "Aquascaping Tool Kit 3 Piece", "price": 34.99, "compareAtPrice": 44.99,
               "features": ["Ergonomic non-slip handles","Rust-resistant stainless steel","Carrying case included","Ideal for nano to medium tanks"],
               "specs": {"Material":"Stainless Steel","Handle":"Aluminum Alloy","Pieces":"3","Weight":"210g"},
               "description": "Essential 3-piece aquascaping kit with tweezers, scissors, and spatula.",
               "rating": 4.7, "reviews": 234, "badge": "Best Seller", "featured": True},
    "AC-002": {"title": "Aquascaping Tool Kit 5 Piece", "price": 49.99, "compareAtPrice": 64.99,
               "features": ["5 essential tools","Silicone ergonomic handles","Premium stainless steel","Zippered case included"],
               "specs": {"Material":"Stainless Steel","Handle":"Silicone Grip","Pieces":"5","Weight":"340g"},
               "description": "Complete 5-piece professional set for serious aquascapers.",
               "rating": 4.8, "reviews": 189, "badge": "Popular", "featured": True},
    "AC-003": {"title": "Curved Planting Tweezers 10 Inch", "price": 14.99,
               "features": ["Curved tip for precise placement","Anti-slip textured handle","Fine serrated grip","10-inch reach"],
               "specs": {"Length":"10 in (25cm)","Material":"Stainless Steel","Tip":"Curved Fine","Weight":"45g"},
               "description": "Precision curved tweezers for planting stems and moss in tight spaces.",
               "rating": 4.6, "reviews": 312},
    "AC-009": {"title": "Aquascaping Substrate Rake", "price": 13.99,
               "features": ["4-tine rake design","Create planting rows","Level substrate","Comfortable grip handle"],
               "specs": {"Material":"Stainless Steel","Length":"10 in (25cm)","Tines":"4","Weight":"70g"},
               "description": "Mini rake for creating furrows and patterns in substrate.",
               "rating": 4.2, "reviews": 43},
    "AC-041": {"title": "Lava Rock Set 10 lbs", "price": 24.99,
               "features": ["Lightweight porous rock","Great for biofiltration","Neutral water params","Perfect for moss attachment"],
               "specs": {"Type":"Lava Rock","Weight":"10 lbs","Pieces":"6-10","Origin":"Indonesia"},
               "description": "Lightweight porous lava rock set for freshwater and planted aquariums.",
               "rating": 4.4, "reviews": 167},
    "AC-043": {"title": "Ceramic Cave Set 3 Pieces", "price": 24.99, "compareAtPrice": 32.99,
               "features": ["3 different sizes","Natural earth-tone colors","Stackable design","Shrimp-safe edges"],
               "specs": {"Material":"Ceramic","Sizes":"2/3/4 in (5/8/10cm)","Weight":"340g"},
               "description": "Set of 3 ceramic caves in varying sizes for shrimp colonies and fish.",
               "rating": 4.5, "reviews": 112, "badge": "Popular"},
    "AC-044": {"title": "Moss Attachment Platform", "price": 8.99,
               "features": ["Rust-proof stainless mesh","Perfect for moss walls","Flexible and cuttable","Easy to attach"],
               "specs": {"Material":"Stainless Steel Mesh","Size":"6x6 in (15x15cm)","Shape":"Square","Weight":"30g"},
               "description": "Stainless steel mesh platform for growing moss walls and carpets.",
               "rating": 4.2, "reviews": 78},
    "AC-059": {"title": "Fish Food Dispenser Container", "price": 11.99,
               "features": ["Push-button dispensing","Controlled portion size","Moisture-proof","Clear window"],
               "specs": {"Material":"BPA-Free Plastic","Capacity":"6 oz (180ml)","Dispenser":"Push Button"},
               "description": "Push-button dispenser for controlled fish food portions.",
               "rating": 4.1, "reviews": 92},
    "AC-074": {"title": "Feeding Tweezers Set 2 Sizes", "price": 19.99,
               "features": ["Two essential sizes","Curved + straight tips","Comfortable grips","Versatile feeding"],
               "specs": {"Sizes":"10 + 14 in (25+35cm)","Material":"Stainless Steel","Tips":"Curved + Straight","Weight":"100g"},
               "description": "Set of 2 feeding tweezers - one curved, one straight - for varied feeding needs.",
               "rating": 4.4, "reviews": 78},
}

# Slugs and categories for all products
META = {
    "AC-001": ("aquascaping-tool-kit-3-piece","aquascaping-tools","Tool Kits"),
    "AC-002": ("aquascaping-tool-kit-5-piece","aquascaping-tools","Tool Kits"),
    "AC-003": ("curved-planting-tweezers-10-inch","aquascaping-tools","Tweezers"),
    "AC-004": ("straight-planting-tweezers-12-inch","aquascaping-tools","Tweezers"),
    "AC-005": ("curved-aquascaping-scissors-10-inch","aquascaping-tools","Scissors"),
    "AC-006": ("wave-blade-aquascaping-scissors","aquascaping-tools","Scissors"),
    "AC-007": ("aquascaping-sand-flattener-tool","aquascaping-tools","Shaping Tools"),
    "AC-008": ("aquascaping-spatula-tool","aquascaping-tools","Shaping Tools"),
    "AC-009": ("aquascaping-substrate-rake","aquascaping-tools","Shaping Tools"),
    "AC-010": ("planting-tweezers-set-3-sizes","aquascaping-tools","Tweezers"),
    "AC-011": ("precision-trimming-scissors-short","aquascaping-tools","Scissors"),
    "AC-012": ("long-reach-planting-tweezers-15-inch","aquascaping-tools","Tweezers"),
    "AC-013": ("spring-loaded-planting-tweezers","aquascaping-tools","Tweezers"),
    "AC-014": ("aquascaping-tool-kit-deluxe-7-piece","aquascaping-tools","Tool Kits"),
    "AC-015": ("wavy-trimming-scissors-12-inch","aquascaping-tools","Scissors"),
    "AC-016": ("straight-aquascaping-scissors-10-inch","aquascaping-tools","Scissors"),
    "AC-017": ("mini-aquascaping-tool-set-nano","aquascaping-tools","Tool Kits"),
    "AC-018": ("curved-planting-tweezers-8-inch","aquascaping-tools","Tweezers"),
    "AC-019": ("double-ended-aquascaping-spatula","aquascaping-tools","Shaping Tools"),
    "AC-020": ("professional-aquascaping-kit-pro","aquascaping-tools","Tool Kits"),
    "AC-021": ("magnetic-aquarium-glass-cleaner-medium","aquarium-cleaning","Glass Cleaners"),
    "AC-022": ("magnetic-aquarium-glass-cleaner-large","aquarium-cleaning","Glass Cleaners"),
    "AC-023": ("algae-scraper-blade-cleaner","aquarium-cleaning","Glass Cleaners"),
    "AC-024": ("aquarium-gravel-cleaner-siphon","aquarium-cleaning","Gravel Cleaners"),
    "AC-025": ("electric-aquarium-gravel-cleaner","aquarium-cleaning","Gravel Cleaners"),
    "AC-026": ("aquarium-water-changer-system","aquarium-cleaning","Gravel Cleaners"),
    "AC-027": ("premium-fine-mesh-fish-net","aquarium-cleaning","Nets"),
    "AC-028": ("aquarium-algae-brush-set","aquarium-cleaning","Brushes"),
    "AC-029": ("magnetic-glass-cleaner-nano-tank","aquarium-cleaning","Glass Cleaners"),
    "AC-030": ("siphon-starter-bulb","aquarium-cleaning","Accessories"),
    "AC-031": ("filter-cleaning-brush-set","aquarium-cleaning","Brushes"),
    "AC-032": ("long-handle-glass-scraper","aquarium-cleaning","Glass Cleaners"),
    "AC-033": ("gravel-vacuum-kit","aquarium-cleaning","Gravel Cleaners"),
    "AC-034": ("aquarium-cleaning-kit-complete","aquarium-cleaning","Kits"),
    "AC-035": ("magnetic-cleaner-with-scraper-blade","aquarium-cleaning","Glass Cleaners"),
    "AC-036": ("premium-fish-net-set-3-sizes","aquarium-cleaning","Nets"),
    "AC-037": ("natural-dragon-stone-set","tank-decoration","Hardscape Stone"),
    "AC-038": ("natural-dragon-stone-large","tank-decoration","Hardscape Stone"),
    "AC-039": ("spider-wood-small-pieces","tank-decoration","Hardscape Wood"),
    "AC-040": ("spider-wood-large-feature-piece","tank-decoration","Hardscape Wood"),
    "AC-041": ("lava-rock-set-10-lbs","tank-decoration","Hardscape Stone"),
    "AC-042": ("ceramic-cave-decoration-small","tank-decoration","Caves & Hides"),
    "AC-043": ("ceramic-cave-set-3-pieces","tank-decoration","Caves & Hides"),
    "AC-044": ("moss-attachment-platform","tank-decoration","Attachment"),
    "AC-045": ("natural-aquascaping-wood-branch","tank-decoration","Hardscape Wood"),
    "AC-046": ("seiryu-stone-set-premium","tank-decoration","Hardscape Stone"),
    "AC-047": ("ceramic-pipe-decoration-set","tank-decoration","Caves & Hides"),
    "AC-048": ("moss-wall-platform-large","tank-decoration","Attachment"),
    "AC-049": ("mountain-stone-set-iwagumi","tank-decoration","Hardscape Stone"),
    "AC-050": ("driftwood-feature-piece-extra-large","tank-decoration","Hardscape Wood"),
    "AC-051": ("mini-ceramic-cave-set-5-pieces","tank-decoration","Caves & Hides"),
    "AC-052": ("hardscape-combo-set-stone-wood","tank-decoration","Combo Sets"),
    "AC-053": ("aquarium-tool-holder-stand","tank-organization","Tool Holders"),
    "AC-054": ("magnetic-tool-bar-aquarium","tank-organization","Tool Holders"),
    "AC-055": ("airtight-fish-food-container","tank-organization","Food Storage"),
    "AC-056": ("aquarium-cable-organizer-clips","tank-organization","Cable Management"),
    "AC-057": ("aquarium-cabinet-organizer","tank-organization","Cabinet Storage"),
    "AC-058": ("wall-mount-tool-rack","tank-organization","Tool Holders"),
    "AC-059": ("fish-food-dispenser-container","tank-organization","Food Storage"),
    "AC-060": ("cable-management-sleeve-2-pack","tank-organization","Cable Management"),
    "AC-061": ("deluxe-tool-stand-rotating","tank-organization","Tool Holders"),
    "AC-062": ("fish-food-storage-set-3-containers","tank-organization","Food Storage"),
    "AC-063": ("suction-cup-cable-organizer","tank-organization","Cable Management"),
    "AC-064": ("magnetic-tool-strip-aquarium","tank-organization","Tool Holders"),
    "AC-065": ("aquarium-drawer-organizer-insert","tank-organization","Cabinet Storage"),
    "AC-066": ("cable-tie-mounting-kit-50-pack","tank-organization","Cable Management"),
    "AC-067": ("wall-mount-food-container","tank-organization","Food Storage"),
    "AC-068": ("multi-tool-holder-clip-tank-rim","tank-organization","Tool Holders"),
    "AC-069": ("aquarium-feeding-ring-2-pack","feeding-accessories","Feeding Rings"),
    "AC-070": ("feeding-tweezers-extra-long","feeding-accessories","Feeding Tools"),
    "AC-071": ("automatic-fish-feeder","feeding-accessories","Auto Feeders"),
    "AC-072": ("clear-feeding-dish-suction-cup","feeding-accessories","Feeding Dishes"),
    "AC-073": ("worm-feeder-cone","feeding-accessories","Feeding Dishes"),
    "AC-074": ("feeding-tweezers-set-2-sizes","feeding-accessories","Feeding Tools"),
    "AC-075": ("fish-food-container-set-3-pack","feeding-accessories","Food Storage"),
    "AC-076": ("feeding-station-deluxe","feeding-accessories","Feeding Rings"),
    "AC-077": ("pellet-feeder-spoon","feeding-accessories","Feeding Tools"),
    "AC-078": ("vacuum-food-clip-for-veggies","feeding-accessories","Feeding Tools"),
    "AC-079": ("vacation-feeding-blocks-7-day","feeding-accessories","Auto Feeders"),
    "AC-080": ("dual-chamber-automatic-feeder","feeding-accessories","Auto Feeders"),
    "AC-081": ("curved-feeding-tweezers","feeding-accessories","Feeding Tools"),
    "AC-082": ("breeder-feeder-box","feeding-accessories","Feeding Dishes"),
    "AC-083": ("fish-food-measure-scoop-set","feeding-accessories","Feeding Tools"),
    "AC-084": ("feeding-tongs-18-inch","feeding-accessories","Feeding Tools"),
}

# Check which image files exist
img_dir = Path(__file__).parent.parent / "public" / "images" / "products"

def get_image_ext(pid, idx=0):
    """Check which image extension exists on disk."""
    for ext in [".jpg", ".webp", ".png", ".svg"]:
        if (img_dir / f"{pid}_{idx}{ext}").exists():
            return ext
    return ".webp"  # default

# Featured products
FEATURED = {"AC-001", "AC-002", "AC-021", "AC-037", "AC-053", "AC-069"}

# Secondary images
SECONDARY = {"AC-001", "AC-002", "AC-021", "AC-037"}

# Build product entries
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

for item in amazon:
    pid = item["id"]
    slug, cat, sub = META[pid]
    
    # Skip products without real Amazon data
    if not item.get("title") or item.get("price", 0) <= 0:
        print(f"  SKIP {pid} - no Amazon data")
        continue
    
    # Fallback only for specs/features/description enrichment
    fb = FALLBACK.get(pid, {})
    
    title = item.get("title") or fb.get("title", slug.replace("-", " ").title())
    price = item.get("price") or fb.get("price", 9.99)
    if price <= 0:
        price = fb.get("price", 9.99)
    
    rating = item.get("rating") or fb.get("rating", 4.0)
    if rating <= 0:
        rating = fb.get("rating", 4.0)
    
    reviews = item.get("reviews") or fb.get("reviews", 0)
    
    features = item.get("features") or fb.get("features", ["Quality construction", "Aquarium safe", "Easy to use"])
    if not features:
        features = fb.get("features", ["Quality construction", "Aquarium safe", "Easy to use"])
    
    description = item.get("description") or fb.get("description", f"{title} for your aquarium.")
    if not description:
        description = fb.get("description", f"{title} for your aquarium.")
    
    specs = item.get("specs") or fb.get("specs", {})
    if not specs:
        specs = fb.get("specs", {})
    
    compare_at = fb.get("compareAtPrice")
    badge = fb.get("badge")
    featured = pid in FEATURED
    
    # Build image array
    ext = get_image_ext(pid, 0)
    images = [f"/images/products/{pid}_0{ext}"]
    if pid in SECONDARY:
        ext1 = get_image_ext(pid, 1)
        images.append(f"/images/products/{pid}_1{ext1}")
    
    # Escape strings for TypeScript
    def esc(s):
        return s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ").strip()
    
    title = esc(title[:200])
    description = esc(description[:500])
    
    # Build features array
    feat_str = ", ".join([f'"{esc(f)}"' for f in features[:6]])
    
    # Build specs object
    spec_entries = ", ".join([f'{k}: "{esc(v)}"' for k, v in specs.items()])
    
    # Build entry
    entry = f'  {{'
    entry += f' id: "{pid}", slug: "{slug}", title: "{title}", category: "{cat}", subcategory: "{sub}", price: {price},'
    if compare_at:
        entry += f' compareAtPrice: {compare_at},'
    imgs_str = ", ".join(['"' + img + '"' for img in images])
    entry += f' images: [{imgs_str}],'
    entry += f' specs: {{ {spec_entries} }},'
    entry += f' description: "{description}",'
    entry += f' features: [{feat_str}],'
    entry += f' rating: {rating}, reviews: {reviews},'
    if badge:
        entry += f' badge: "{badge}",'
    if featured:
        entry += f' featured: true,'
    entry += " },"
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
print(f"Generated {OUTPUT}")
print(f"Products: {len(amazon)}")
has = sum(1 for d in amazon if d.get("title") and d.get("price", 0) > 0)
print(f"With Amazon data: {has}")
print(f"Fallback: {len(amazon) - has}")
