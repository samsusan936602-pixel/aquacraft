import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./src/app/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/components/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    extend: {
      colors: {
        "bg-primary": "#F8F9FA",
        "bg-secondary": "#FFFFFF",
        "bg-elevated": "#EDF2F7",
        "bg-hover": "#E2E8F0",
        "bg-dark": "#012A36",
        ocean: "#0A3D62",
        "ocean-light": "#1B5E8C",
        "ocean-dark": "#062C45",
        forest: "#2D6A4F",
        "forest-light": "#40916C",
        aqua: "#00B4D8",
        "aqua-light": "#48CAE4",
        "aqua-glow": "#90E0EF",
        // Compatibility aliases for existing interactive components.
        // They intentionally use the AquaCraft ocean palette rather than a separate gold theme.
        gold: "#00B4D8",
        "gold-light": "#90E0EF",
        "gold-dark": "#0A3D62",
        cream: "#F8F9FA",
        "text-primary": "#012A36",
        "text-secondary": "#4A5568",
        "text-muted": "#94A3B8",
        border: "#CBD5E1",
        "border-light": "#E2E8F0",
      },
      fontFamily: {
        display: ["var(--font-display)", "Playfair Display", "serif"],
        body: ["var(--font-body)", "Inter", "sans-serif"],
      },
      backgroundImage: {
        "ocean-gradient": "linear-gradient(135deg, #0A3D62 0%, #00B4D8 100%)",
        "forest-gradient": "linear-gradient(135deg, #2D6A4F 0%, #40916C 100%)",
        "aqua-gradient": "linear-gradient(135deg, #00B4D8 0%, #90E0EF 100%)",
        "gold-gradient": "linear-gradient(135deg, #0A3D62 0%, #00B4D8 100%)",
        "dark-gradient": "linear-gradient(180deg, #012A36 0%, #0A3D62 100%)",
        "cream-gradient": "linear-gradient(180deg, #F8F9FA 0%, #EDF2F7 100%)",
      },
      animation: {
        "fade-in": "fadeIn 0.6s ease-out",
        "slide-up": "slideUp 0.5s ease-out",
        "float": "float 3s ease-in-out infinite",
      },
      keyframes: {
        fadeIn: {
          "0%": { opacity: "0" },
          "100%": { opacity: "1" },
        },
        slideUp: {
          "0%": { opacity: "0", transform: "translateY(20px)" },
          "100%": { opacity: "1", transform: "translateY(0)" },
        },
        float: {
          "0%, 100%": { transform: "translateY(0)" },
          "50%": { transform: "translateY(-10px)" },
        },
      },
    },
  },
  plugins: [],
};

export default config;
