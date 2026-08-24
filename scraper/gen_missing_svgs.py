"""Regenerate missing SVG placeholders."""
from pathlib import Path

d = Path(__file__).parent.parent / "public" / "images" / "products"

products = [
    ("AC-023", "Algae Scraper Blade Cleaner", "#2D6A4F", "#52B788"),
    ("AC-027", "Premium Fine Mesh Fish Net", "#2D6A4F", "#52B788"),
    ("AC-030", "Siphon Starter Bulb", "#1B2838", "#4A90D9"),
    ("AC-044", "Moss Attachment Platform", "#5C4033", "#8B6914"),
    ("AC-045", "Natural Aquascaping Wood Branch", "#5C4033", "#8B6914"),
    ("AC-060", "Cable Management Sleeve 2 Pack", "#1B2838", "#4A90D9"),
    ("AC-072", "Clear Feeding Dish Suction Cup", "#D4A574", "#E6C28E"),
]

for pid, name, c1, c2 in products:
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="800" height="800" viewBox="0 0 800 800">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{c1}"/>
      <stop offset="100%" stop-color="{c2}"/>
    </linearGradient>
  </defs>
  <rect fill="url(#g)" width="800" height="800"/>
  <circle cx="650" cy="150" r="300" fill="rgba(255,255,255,0.03)"/>
  <circle cx="-50" cy="700" r="200" fill="rgba(0,0,0,0.05)"/>
  <text x="400" y="450" text-anchor="middle" fill="white" font-family="Playfair Display, Georgia, serif" font-size="64" font-weight="bold">AquaCraft</text>
  <text x="400" y="520" text-anchor="middle" fill="rgba(255,255,255,0.6)" font-family="Inter, Arial, sans-serif" font-size="24" letter-spacing="4">{pid}</text>
  <text x="400" y="570" text-anchor="middle" fill="rgba(255,255,255,0.4)" font-family="Inter, Arial, sans-serif" font-size="18">{name[:45]}</text>
</svg>'''
    (d / f"{pid}_0.svg").write_text(svg, encoding="utf-8")
    print(f"Created {pid}_0.svg")

print("Done")
