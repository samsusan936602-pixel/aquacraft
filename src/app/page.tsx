import { Hero } from "@/components/home/Hero";
import { CategoryGrid } from "@/components/home/CategoryGrid";
import { BuilderFavorites } from "@/components/home/BuilderFavorites";
import { ProcessSection } from "@/components/home/ProcessSection";

export default function Home() {
  return (
    <>
      <Hero />
      <CategoryGrid />
      <BuilderFavorites />
      <ProcessSection />
    </>
  );
}
