export interface Category {
  slug: string;
  title: string;
  description: string;
  subcategories: string[];
}

export const categories: Category[] = [
  {
    slug: "aquascaping-tools",
    title: "Aquascaping Tools",
    description: "Premium stainless steel tweezers, scissors, spatulas, and complete tool kits for precision aquascaping.",
    subcategories: ["Tool Kits", "Tweezers", "Scissors", "Shaping Tools"],
  },
  {
    slug: "aquarium-cleaning",
    title: "Aquarium Cleaning",
    description: "Magnetic cleaners, algae scrapers, gravel vacuums, water changers, and maintenance kits for a pristine tank.",
    subcategories: ["Glass Cleaners", "Gravel Cleaners", "Nets", "Brushes", "Kits"],
  },
  {
    slug: "tank-decoration",
    title: "Tank Decoration",
    description: "Natural hardscape materials — dragon stone, seiryu stone, spider wood, driftwood, and ceramic caves.",
    subcategories: ["Hardscape Stone", "Hardscape Wood", "Caves & Hides", "Combo Sets"],
  },
  {
    slug: "tank-organization",
    title: "Tank Organization",
    description: "Tool holders, cable management, food storage, and cabinet organizers for a tidy aquarium area.",
    subcategories: ["Tool Holders", "Food Storage", "Cable Management", "Cabinet Storage"],
  },
  {
    slug: "feeding-accessories",
    title: "Feeding Accessories",
    description: "Automatic feeders, feeding rings, tweezers, dishes, and portion control tools for precise feeding.",
    subcategories: ["Feeding Rings", "Feeding Tools", "Auto Feeders", "Feeding Dishes"],
  },
];

export function getCategory(slug: string): Category | undefined {
  return categories.find((c) => c.slug === slug);
}

export function getAllCategories(): Category[] {
  return categories;
}
