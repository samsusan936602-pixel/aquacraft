import { notFound } from "next/navigation";
import Link from "next/link";
import { products, getProduct, getProductsByCategory, getRelatedProducts } from "@/lib/data/products";
import { categories, getCategory } from "@/lib/data/categories";
import { ProductDetail } from "@/components/product/ProductDetail";
import { ProductCard } from "@/components/product/ProductCard";
import { FadeIn } from "@/components/animations/FadeIn";
import { ArrowRight } from "lucide-react";

export function generateStaticParams() {
  return [
    ...products.map((p) => ({ slug: p.slug })),
    ...categories.map((c) => ({ slug: c.slug })),
  ];
}

export default function SlugPage({ params }: { params: { slug: string } }) {
  const { slug } = params;
  const category = getCategory(slug);
  const product = getProduct(slug);

  if (category) {
    const catProducts = getProductsByCategory(slug);
    return (
      <div className="container-custom py-10">
        <FadeIn className="text-center mb-10">
          <p className="text-gold text-sm tracking-widest uppercase mb-2">{category.subcategories.length} Subcategories</p>
          <h1 className="font-display text-4xl md:text-5xl tracking-wider">{category.title.toUpperCase()}</h1>
          <p className="text-text-secondary mt-3 max-w-2xl mx-auto">{category.description}</p>
        </FadeIn>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
          {catProducts.map((p) => (
            <ProductCard key={p.id} product={p} />
          ))}
        </div>
      </div>
    );
  }

  if (product) {
    const related = getRelatedProducts(slug);
    return (
      <>
        <ProductDetail product={product} />
        {related.length > 0 && (
          <div className="container-custom py-10">
            <FadeIn className="text-center mb-8">
              <h2 className="font-display text-3xl tracking-wider">RELATED PRODUCTS</h2>
            </FadeIn>
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
              {related.map((p) => (
                <ProductCard key={p.id} product={p} />
              ))}
            </div>
          </div>
        )}
      </>
    );
  }

  notFound();
}
