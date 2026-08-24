"use client";

import { FadeIn } from "@/components/animations/FadeIn";
import { ProductCard } from "@/components/product/ProductCard";
import { getFeaturedProducts } from "@/lib/data/products";

export function BuilderFavorites() {
  const featured = getFeaturedProducts().slice(0, 5);

  return (
    <section className="py-20 bg-bg-elevated">
      <div className="container-custom">
        <FadeIn className="text-center mb-12">
          <p className="text-aqua text-sm tracking-widest uppercase mb-2">Handpicked</p>
          <h2 className="font-display text-4xl md:text-5xl text-ocean">AquaScaper Favorites</h2>
        </FadeIn>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-5 gap-6">
          {featured.map((product, i) => (
            <FadeIn key={product.id} delay={i * 0.1}>
              <ProductCard product={product} />
            </FadeIn>
          ))}
        </div>
      </div>
    </section>
  );
}
