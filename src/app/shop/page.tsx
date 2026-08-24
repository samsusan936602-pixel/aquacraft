import { getAllProducts } from "@/lib/data/products";
import { ProductCard } from "@/components/product/ProductCard";
import { FadeIn } from "@/components/animations/FadeIn";

export default function ShopPage() {
  const products = getAllProducts();

  return (
    <div className="container-custom py-10">
      <FadeIn className="text-center mb-10">
        <p className="text-gold text-sm tracking-widest uppercase mb-2">All Products</p>
        <h1 className="font-display text-4xl md:text-5xl tracking-wider">ALL PRODUCTS</h1>
      </FadeIn>
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
        {products.map((product) => (
          <ProductCard key={product.id} product={product} />
        ))}
      </div>
    </div>
  );
}
