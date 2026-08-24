"""Generate professional SVG placeholder images for AquaCraft products."""
from pathlib import Path

OUTPUT_DIR = Path(__file__).parent.parent / "public" / "images" / "products"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Category color themes
THEMES = {
    "AC": {  # default/aquascaping tools
        "bg1": "#0A3D62", "bg2": "#00B4D8", "icon": "tools",
        "pattern": "M300 100L500 300L300 500L100 300Z",
    },
    "CL": {  # cleaning
        "bg1": "#2D6A4F", "bg2": "#52B788", "icon": "clean",
        "pattern": "M100 100h400v400H100z",
    },
    "DE": {  # decoration
        "bg1": "#5C4033", "bg2": "#8B6914", "icon": "decor",
        "pattern": "M300 80L520 300L300 520L80 300Z",
    },
    "OR": {  # organization
        "bg1": "#1B2838", "bg2": "#4A90D9", "icon": "org",
        "pattern": "M150 150h300v300H150z",
    },
    "FE": {  # feeding
        "bg1": "#D4A574", "bg2": "#E6C28E", "icon": "feed",
        "pattern": "M300 120C420 120 480 240 480 300C480 360 420 480 300 480C180 480 120 360 120 300C120 240 180 120 300 120Z",
    },
}

PRODUCTS = [
    ("AC-001", "Aquascaping Tool Kit 3 Piece", "AC"),
    ("AC-002", "Aquascaping Tool Kit 5 Piece", "AC"),
    ("AC-003", "Curved Planting Tweezers 10\"", "AC"),
    ("AC-004", "Straight Planting Tweezers 12\"", "AC"),
    ("AC-005", "Curved Aquascaping Scissors 10\"", "AC"),
    ("AC-006", "Wave Blade Aquascaping Scissors", "AC"),
    ("AC-007", "Aquascaping Sand Flattener Tool", "AC"),
    ("AC-008", "Aquascaping Spatula Tool", "AC"),
    ("AC-009", "Aquascaping Substrate Rake", "AC"),
    ("AC-010", "Planting Tweezers Set 3 Sizes", "AC"),
    ("AC-011", "Precision Trimming Scissors Short", "AC"),
    ("AC-012", "Long Reach Planting Tweezers 15\"", "AC"),
    ("AC-013", "Spring Loaded Planting Tweezers", "AC"),
    ("AC-014", "Aquascaping Tool Kit Deluxe 7pc", "AC"),
    ("AC-015", "Wavy Trimming Scissors 12\"", "AC"),
    ("AC-016", "Straight Aquascaping Scissors 10\"", "AC"),
    ("AC-017", "Mini Aquascaping Tool Set Nano", "AC"),
    ("AC-018", "Curved Planting Tweezers 8\"", "AC"),
    ("AC-019", "Double Ended Aquascaping Spatula", "AC"),
    ("AC-020", "Professional Aquascaping Kit Pro", "AC"),
    ("AC-021", "Magnetic Glass Cleaner Medium", "CL"),
    ("AC-022", "Magnetic Glass Cleaner Large", "CL"),
    ("AC-023", "Algae Scraper Blade Cleaner", "CL"),
    ("AC-024", "Aquarium Gravel Cleaner Siphon", "CL"),
    ("AC-025", "Electric Aquarium Gravel Cleaner", "CL"),
    ("AC-026", "Aquarium Water Changer System", "CL"),
    ("AC-027", "Premium Fine Mesh Fish Net", "CL"),
    ("AC-028", "Aquarium Algae Brush Set", "CL"),
    ("AC-029", "Magnetic Glass Cleaner Nano Tank", "CL"),
    ("AC-030", "Siphon Starter Bulb", "CL"),
    ("AC-031", "Filter Cleaning Brush Set", "CL"),
    ("AC-032", "Long Handle Glass Scraper", "CL"),
    ("AC-033", "Gravel Vacuum Kit", "CL"),
    ("AC-034", "Aquarium Cleaning Kit Complete", "CL"),
    ("AC-035", "Magnetic Cleaner with Scraper Blade", "CL"),
    ("AC-036", "Premium Fish Net Set 3 Sizes", "CL"),
    ("AC-037", "Natural Dragon Stone Set", "DE"),
    ("AC-038", "Natural Dragon Stone Large", "DE"),
    ("AC-039", "Spider Wood Small Pieces", "DE"),
    ("AC-040", "Spider Wood Large Feature Piece", "DE"),
    ("AC-041", "Lava Rock Set 10 lbs", "DE"),
    ("AC-042", "Ceramic Cave Decoration Small", "DE"),
    ("AC-043", "Ceramic Cave Set 3 Pieces", "DE"),
    ("AC-044", "Moss Attachment Platform", "DE"),
    ("AC-045", "Natural Aquascaping Wood Branch", "DE"),
    ("AC-046", "Seiryu Stone Set Premium", "DE"),
    ("AC-047", "Ceramic Pipe Decoration Set", "DE"),
    ("AC-048", "Moss Wall Platform Large", "DE"),
    ("AC-049", "Mountain Stone Set Iwagumi", "DE"),
    ("AC-050", "Driftwood Feature Piece XL", "DE"),
    ("AC-051", "Mini Ceramic Cave Set 5 Pieces", "DE"),
    ("AC-052", "Hardscape Combo Set Stone Wood", "DE"),
    ("AC-053", "Aquarium Tool Holder Stand", "OR"),
    ("AC-054", "Magnetic Tool Bar Aquarium", "OR"),
    ("AC-055", "Airtight Fish Food Container", "OR"),
    ("AC-056", "Aquarium Cable Organizer Clips", "OR"),
    ("AC-057", "Aquarium Cabinet Organizer", "OR"),
    ("AC-058", "Wall Mount Tool Rack", "OR"),
    ("AC-059", "Fish Food Dispenser Container", "OR"),
    ("AC-060", "Cable Management Sleeve 2 Pack", "OR"),
    ("AC-061", "Deluxe Tool Stand Rotating", "OR"),
    ("AC-062", "Fish Food Storage Set 3 Containers", "OR"),
    ("AC-063", "Suction Cup Cable Organizer", "OR"),
    ("AC-064", "Magnetic Tool Strip Aquarium", "OR"),
    ("AC-065", "Aquarium Drawer Organizer Insert", "OR"),
    ("AC-066", "Cable Tie Mounting Kit 50 Pack", "OR"),
    ("AC-067", "Wall Mount Food Container", "OR"),
    ("AC-068", "Multi Tool Holder Clip Tank Rim", "OR"),
    ("AC-069", "Aquarium Feeding Ring 2 Pack", "FE"),
    ("AC-070", "Feeding Tweezers Extra Long", "FE"),
    ("AC-071", "Automatic Fish Feeder", "FE"),
    ("AC-072", "Clear Feeding Dish Suction Cup", "FE"),
    ("AC-073", "Worm Feeder Cone", "FE"),
    ("AC-074", "Feeding Tweezers Set 2 Sizes", "FE"),
    ("AC-075", "Fish Food Container Set 3 Pack", "FE"),
    ("AC-076", "Feeding Station Deluxe", "FE"),
    ("AC-077", "Pellet Feeder Spoon", "FE"),
    ("AC-078", "Vacuum Food Clip for Veggies", "FE"),
    ("AC-079", "Vacation Feeding Blocks 7 Day", "FE"),
    ("AC-080", "Dual Chamber Automatic Feeder", "FE"),
    ("AC-081", "Curved Feeding Tweezers", "FE"),
    ("AC-082", "Breeder Feeder Box", "FE"),
    ("AC-083", "Fish Food Measure Scoop Set", "FE"),
    ("AC-084", "Feeding Tongs 18\"", "FE"),
]

# Category icons as SVG path data
CATEGORY_ICONS = {
    "AC": '<g transform="translate(200,120)" fill="none" stroke="rgba(255,255,255,0.15)" stroke-width="3"><line x1="40" y1="20" x2="200" y2="20"/><line x1="40" y1="60" x2="200" y2="60"/><line x1="40" y1="100" x2="200" y2="100"/><line x1="40" y1="140" x2="200" y2="140"/><line x1="40" y1="180" x2="200" y2="180"/><line x1="40" y1="220" x2="200" y2="220"/><line x1="40" y1="20" x2="40" y2="220"/><line x1="90" y1="20" x2="90" y2="220"/><line x1="140" y1="20" x2="140" y2="220"/><line x1="200" y1="20" x2="200" y2="220"/><circle cx="80" cy="40" r="8" fill="rgba(255,255,255,0.2)" stroke="none"/><circle cx="130" cy="80" r="8" fill="rgba(255,255,255,0.2)" stroke="none"/><circle cx="180" cy="120" r="8" fill="rgba(255,255,255,0.2)" stroke="none"/></g>',
    "CL": '<g transform="translate(200,100)" fill="none" stroke="rgba(255,255,255,0.15)" stroke-width="3"><circle cx="120" cy="120" r="100"/><circle cx="120" cy="120" r="60"/><circle cx="120" cy="120" r="20" fill="rgba(255,255,255,0.15)" stroke="none"/><line x1="220" y1="120" x2="280" y2="120"/><line x1="120" y1="220" x2="120" y2="280"/><path d="M160 160 L240 240" stroke-dasharray="6 6"/></g>',
    "DE": '<g transform="translate(100,80)" fill="none" stroke="rgba(255,255,255,0.12)" stroke-width="2"><path d="M200 280 L100 180 L150 130 L250 230 Z" fill="rgba(255,255,255,0.05)"/><path d="M250 130 L350 230 L300 280 L200 180 Z" fill="rgba(255,255,255,0.05)"/><path d="M150 180 L350 180" stroke-width="1" stroke-dasharray="4 4"/><path d="M100 230 L400 230" stroke-width="1" stroke-dasharray="4 4"/><circle cx="300" cy="130" r="20" fill="rgba(255,255,255,0.08)" stroke="none"/><circle cx="140" cy="200" r="15" fill="rgba(255,255,255,0.08)" stroke="none"/><circle cx="380" cy="250" r="12" fill="rgba(255,255,255,0.08)" stroke="none"/></g>',
    "OR": '<g transform="translate(150,100)" fill="none" stroke="rgba(255,255,255,0.15)" stroke-width="2"><rect x="60" y="60" width="120" height="160" rx="8" fill="rgba(255,255,255,0.05)"/><rect x="200" y="60" width="150" height="70" rx="8" fill="rgba(255,255,255,0.05)"/><rect x="200" y="150" width="150" height="70" rx="8" fill="rgba(255,255,255,0.05)"/><line x1="80" y1="100" x2="160" y2="100"/><line x1="80" y1="130" x2="160" y2="130"/><line x1="80" y1="160" x2="160" y2="160"/><line x1="220" y1="90" x2="330" y2="90"/><line x1="220" y1="180" x2="330" y2="180"/></g>',
    "FE": '<g transform="translate(150,100)" fill="none" stroke="rgba(255,255,255,0.15)" stroke-width="2"><circle cx="150" cy="150" r="80" fill="rgba(255,255,255,0.05)"/><circle cx="150" cy="150" r="40" stroke-dasharray="8 8"/><circle cx="150" cy="150" r="8" fill="rgba(255,255,255,0.15)" stroke="none"/><path d="M210 210 L260 260" stroke-width="3"/><path d="M240 240 L270 245" stroke-width="3"/><path d="M240 240 L235 270" stroke-width="3"/><circle cx="80" cy="80" r="6" fill="rgba(255,255,255,0.08)" stroke="none"/><circle cx="220" cy="80" r="6" fill="rgba(255,255,255,0.08)" stroke="none"/><circle cx="80" cy="220" r="6" fill="rgba(255,255,255,0.08)" stroke="none"/></g>',
}

def generate_svg(pid, name, theme_key, variant=0):
    t = THEMES.get(theme_key, THEMES["AC"])
    icon_svg = CATEGORY_ICONS.get(theme_key, CATEGORY_ICONS["AC"])
    
    overlay = ""
    if variant == 1:
        overlay = f'<rect x="250" y="250" width="300" height="300" rx="20" fill="rgba(255,255,255,0.05)" transform="rotate(15 400 400)"/>'
    
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="800" height="800" viewBox="0 0 800 800">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{t['bg1']}"/>
      <stop offset="100%" stop-color="{t['bg2']}"/>
    </linearGradient>
    <linearGradient id="g2" x1="0" y1="1" x2="1" y2="0">
      <stop offset="0" stop-color="{t['bg1']}" stop-opacity="0.3"/>
      <stop offset="100%" stop-color="{t['bg2']}" stop-opacity="0"/>
    </linearGradient>
    <filter id="glow">
      <feGaussianBlur stdDeviation="3" result="blur"/>
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  <rect fill="url(#g)" width="800" height="800"/>
  <rect fill="url(#g2)" width="800" height="800"/>
  <circle cx="650" cy="150" r="300" fill="rgba(255,255,255,0.03)"/>
  <circle cx="-50" cy="700" r="200" fill="rgba(0,0,0,0.05)"/>
  {icon_svg}
  {overlay}
  <text x="400" y="520" text-anchor="middle" fill="white" font-family="Playfair Display, Georgia, serif" font-size="64" font-weight="bold" filter="url(#glow)">AquaCraft</text>
  <text x="400" y="570" text-anchor="middle" fill="rgba(255,255,255,0.6)" font-family="Inter, Arial, sans-serif" font-size="24" letter-spacing="4">{pid}</text>
  <text x="400" y="620" text-anchor="middle" fill="rgba(255,255,255,0.4)" font-family="Inter, Arial, sans-serif" font-size="18">{name[:45]}</text>
</svg>'''
    return svg


def generate_alt_svg(pid, name, theme_key, variant=0):
    """Generate an alternative angle/composition variant for secondary images."""
    t = THEMES.get(theme_key, THEMES["AC"])
    
    alt_icons = {
        "AC": '<g transform="translate(150,80)" fill="none" stroke="rgba(255,255,255,0.12)" stroke-width="2"><path d="M200 200 L250 120 L350 120 L400 200 Z" fill="rgba(255,255,255,0.03)"/><path d="M220 200 L260 140 L340 140 L380 200 Z" fill="rgba(255,255,255,0.03)"/><circle cx="240" cy="160" r="4" fill="rgba(255,255,255,0.15)"/><circle cx="360" cy="160" r="4" fill="rgba(255,255,255,0.15)"/><line x1="200" y1="80" x2="400" y2="80"/><line x1="150" y1="260" x2="450" y2="260"/></g>',
        "CL": '<g transform="translate(150,80)" fill="none" stroke="rgba(255,255,255,0.12)" stroke-width="2"><rect x="150" y="150" width="300" height="200" rx="20" fill="rgba(255,255,255,0.03)"/><line x1="180" y1="180" x2="180" y2="320"/><line x1="220" y1="180" x2="220" y2="320"/><line x1="260" y1="180" x2="260" y2="320"/><line x1="300" y1="180" x2="300" y2="320"/><line x1="340" y1="180" x2="340" y2="320"/><line x1="380" y1="180" x2="380" y2="320"/><line x1="420" y1="180" x2="420" y2="320"/></g>',
        "DE": '<g transform="translate(100,60)" fill="none" stroke="rgba(255,255,255,0.12)" stroke-width="2"><circle cx="300" cy="220" r="120" fill="rgba(255,255,255,0.03)"/><circle cx="250" cy="180" r="60" fill="rgba(255,255,255,0.03)"/><ellipse cx="350" cy="300" rx="80" ry="40" fill="rgba(255,255,255,0.03)"/><circle cx="220" cy="160" r="8" fill="rgba(255,255,255,0.1)"/><circle cx="280" cy="150" r="8" fill="rgba(255,255,255,0.1)"/><circle cx="250" cy="200" r="8" fill="rgba(255,255,255,0.1)"/></g>',
    }
    icon = alt_icons.get(theme_key, alt_icons["AC"])
    
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="800" height="800" viewBox="0 0 800 800">
  <defs>
    <linearGradient id="g" x1="1" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{t['bg2']}"/>
      <stop offset="100%" stop-color="{t['bg1']}"/>
    </linearGradient>
    <filter id="glow">
      <feGaussianBlur stdDeviation="3" result="blur"/>
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  <rect fill="url(#g)" width="800" height="800"/>
  <circle cx="400" cy="400" r="350" fill="none" stroke="rgba(255,255,255,0.05)" stroke-width="1"/>
  <circle cx="400" cy="400" r="250" fill="none" stroke="rgba(255,255,255,0.05)" stroke-width="1"/>
  {icon}
  <text x="400" y="520" text-anchor="middle" fill="white" font-family="Playfair Display, Georgia, serif" font-size="48" font-weight="bold" filter="url(#glow)">AquaCraft</text>
  <text x="400" y="570" text-anchor="middle" fill="rgba(255,255,255,0.6)" font-family="Inter, Arial, sans-serif" font-size="20" letter-spacing="4">{pid}</text>
  <text x="400" y="610" text-anchor="middle" fill="rgba(255,255,255,0.4)" font-family="Inter, Arial, sans-serif" font-size="16">{name[:45]}</text>
</svg>'''
    return svg


def main():
    count = 0
    for pid, name, theme_key in PRODUCTS:
        # Primary image
        svg = generate_svg(pid, name, theme_key, 0)
        path = OUTPUT_DIR / f"{pid}_0.svg"
        with open(path, "w", encoding="utf-8") as f:
            f.write(svg)
        count += 1
        
        # Secondary image for products that have it
        secondary_ids = ["AC-001", "AC-002", "AC-021", "AC-037"]
        if pid in secondary_ids:
            svg2 = generate_alt_svg(pid, name, theme_key, 1)
            path2 = OUTPUT_DIR / f"{pid}_1.svg"
            with open(path2, "w", encoding="utf-8") as f:
                f.write(svg2)
            count += 1
    
    print(f"Generated {count} SVG images in {OUTPUT_DIR}")

if __name__ == "__main__":
    main()
