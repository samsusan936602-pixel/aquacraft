"use client";

import Link from "next/link";
import { Heart, ShoppingCart, Star } from "lucide-react";
import { useCartStore } from "@/lib/store/cart";
import { useWishlistStore } from "@/lib/store/wishlist";
import { useToastStore } from "@/lib/store/toast";
import { formatPrice, calculateDiscount } from "@/lib/utils/format";
import { cn } from "@/lib/utils/cn";
import type { Product } from "@/lib/data/products";

export function ProductCard({ product }: { product: Product }) {
  const addItem = useCartStore((s) => s.addItem);
  const toggleWishlist = useWishlistStore((s) => s.toggle);
  const hasWishlist = useWishlistStore((s) => s.has);
  const addToast = useToastStore((s) => s.addToast);
  const discount = product.compareAtPrice ? calculateDiscount(product.price, product.compareAtPrice) : 0;
  const isWishlisted = hasWishlist(product.id);

  return (
    <div className="group bg-bg-secondary rounded-xl overflow-hidden hover-lift">
      <div className="relative aspect-square overflow-hidden">
        <Link href={`/shop/${product.slug}`}>
          {/* eslint-disable-next-line @next/next/no-img-element */}
          <img
            src={product.images[0]}
            alt={product.title}
            className="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105"
          />
        </Link>
        {product.badge && (
          <span className="absolute top-3 left-3 bg-gold-gradient text-white text-xs font-semibold px-2.5 py-1 rounded-full">
            {product.badge}
          </span>
        )}
        {discount > 0 && (
          <span className="absolute top-3 right-3 bg-red-500 text-white text-xs font-semibold px-2.5 py-1 rounded-full">
            -{discount}%
          </span>
        )}
        <button
          onClick={() => { toggleWishlist(product.id); addToast(isWishlisted ? "Removed from wishlist" : "Added to wishlist", "info"); }}
          className="absolute bottom-3 right-3 w-9 h-9 rounded-full glass-dark flex items-center justify-center opacity-0 group-hover:opacity-100 transition-opacity"
        >
          <Heart className={cn("w-4 h-4", isWishlisted ? "fill-gold text-gold" : "text-text-primary")} />
        </button>
      </div>

      <div className="p-4">
        <Link href={`/shop/${product.slug}`}>
          <h3 className="text-text-primary font-medium text-sm mb-1 line-clamp-1 group-hover:text-gold transition-colors">
            {product.title}
          </h3>
        </Link>
        <div className="flex items-center gap-1 mb-2">
          <Star className="w-3.5 h-3.5 fill-gold text-gold" />
          <span className="text-xs text-text-secondary">{product.rating}</span>
          <span className="text-xs text-text-muted">({product.reviews})</span>
        </div>
        <div className="flex items-center gap-2 mb-3">
          <span className="text-gold font-semibold">{formatPrice(product.price)}</span>
          {product.compareAtPrice && (
            <span className="text-text-muted text-sm line-through">{formatPrice(product.compareAtPrice)}</span>
          )}
        </div>
        <button
          onClick={() => { addItem({ productId: product.id, slug: product.slug, title: product.title, price: product.price, compareAtPrice: product.compareAtPrice, image: product.images[0] }); addToast("Added to cart", "success"); }}
          className="w-full bg-bg-elevated border border-border text-text-primary py-2 rounded-lg text-sm font-medium hover:bg-gold-gradient hover:border-transparent hover:text-white transition-all flex items-center justify-center gap-2"
        >
          <ShoppingCart className="w-4 h-4" /> Add to Cart
        </button>
      </div>
    </div>
  );
}
