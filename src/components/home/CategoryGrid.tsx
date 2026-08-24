"use client";

import Link from "next/link";
import { ArrowRight } from "lucide-react";
import { FadeIn } from "@/components/animations/FadeIn";
import { categories } from "@/lib/data/categories";

const categoryImages: Record<string, string> = {
  "aquascaping-tools": "/images/products/AC-104_0.jpg",
  "aquarium-cleaning": "/images/products/AC-205_0.jpg",
  "tank-decoration": "/images/products/AC-302_0.jpg",
  "tank-organization": "/images/products/AC-401_0.jpg",
  "feeding-accessories": "/images/products/AC-501_0.png",
};

export function CategoryGrid() {
  return (
    <section className="py-20">
      <div className="container-custom">
        <FadeIn className="text-center mb-12">
          <p className="text-aqua text-sm tracking-widest uppercase mb-2">Explore</p>
          <h2 className="font-display text-4xl md:text-5xl text-ocean">Shop by Category</h2>
        </FadeIn>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-6">
          {categories.map((cat, i) => (
            <FadeIn key={cat.slug} delay={i * 0.1}>
              <Link
                href={`/shop/${cat.slug}`}
                className="group relative block rounded-xl overflow-hidden hover-lift bg-white"
              >
                {/* eslint-disable-next-line @next/next/no-img-element */}
                <img
                  src={categoryImages[cat.slug]}
                  alt={cat.title}
                  className="w-full h-64 object-cover transition-transform duration-500 group-hover:scale-105"
                />
                <div className="absolute inset-0 bg-gradient-to-t from-ocean via-ocean/40 to-transparent" />
                <div className="absolute bottom-0 left-0 right-0 p-5">
                  <h3 className="font-display text-2xl text-white mb-1">{cat.title}</h3>
                  <p className="text-gray-300 text-sm mb-3 line-clamp-1">{cat.description}</p>
                  <span className="inline-flex items-center gap-1 text-aqua-glow text-sm font-medium">
                    Shop Now <ArrowRight className="w-4 h-4 group-hover:translate-x-1 transition-transform" />
                  </span>
                </div>
              </Link>
            </FadeIn>
          ))}
        </div>
      </div>
    </section>
  );
}
