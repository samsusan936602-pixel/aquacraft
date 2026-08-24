"use client";

import { useState } from "react";
import { Heart, ShoppingCart, Star, Truck, RotateCcw, ShieldCheck, Check, Minus, Plus } from "lucide-react";
import { useCartStore } from "@/lib/store/cart";
import { useWishlistStore } from "@/lib/store/wishlist";
import { useToastStore } from "@/lib/store/toast";
import { formatPrice, calculateDiscount } from "@/lib/utils/format";
import { cn } from "@/lib/utils/cn";
import type { Product } from "@/lib/data/products";

export function ProductDetail({ product }: { product: Product }) {
  const [activeImage, setActiveImage] = useState(0);
  const [quantity, setQuantity] = useState(1);
  const [selectedVariant, setSelectedVariant] = useState(0);
  const addItem = useCartStore((s) => s.addItem);
  const toggleWishlist = useWishlistStore((s) => s.toggle);
  const hasWishlist = useWishlistStore((s) => s.has);
  const addToast = useToastStore((s) => s.addToast);
  const discount = product.compareAtPrice ? calculateDiscount(product.price, product.compareAtPrice) : 0;
  const isWishlisted = hasWishlist(product.id);

  return (
    <div className="container-custom py-10">
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-10">
        {/* Gallery */}
        <div>
          <div className="aspect-square rounded-xl overflow-hidden bg-bg-secondary mb-4">
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <img src={product.images[activeImage]} alt={product.title} className="w-full h-full object-cover" />
          </div>
          <div className="flex gap-3">
            {product.images.map((img, i) => (
              <button
                key={i}
                onClick={() => setActiveImage(i)}
                className={cn(
                  "w-20 h-20 rounded-lg overflow-hidden border-2 transition-colors",
                  activeImage === i ? "border-gold" : "border-border"
                )}
              >
                {/* eslint-disable-next-line @next/next/no-img-element */}
                <img src={img} alt="" className="w-full h-full object-cover" />
              </button>
            ))}
          </div>
        </div>

        {/* Info */}
        <div>
          {product.badge && (
            <span className="inline-block bg-gold-gradient text-white text-xs font-semibold px-2.5 py-1 rounded-full mb-3">
              {product.badge}
            </span>
          )}
          <h1 className="font-display text-3xl md:text-4xl tracking-wider text-text-primary mb-3">{product.title}</h1>
          <div className="flex items-center gap-2 mb-4">
            <div className="flex items-center gap-0.5">
              {[1,2,3,4,5].map((s) => (
                <Star key={s} className={cn("w-4 h-4", s <= Math.round(product.rating) ? "fill-gold text-gold" : "text-border")} />
              ))}
            </div>
            <span className="text-sm text-text-secondary">{product.rating}</span>
            <span className="text-sm text-text-muted">({product.reviews} reviews)</span>
          </div>

          <div className="flex items-center gap-3 mb-6">
            <span className="text-3xl font-bold text-gold">{formatPrice(product.price)}</span>
            {product.compareAtPrice && (
              <>
                <span className="text-text-muted text-lg line-through">{formatPrice(product.compareAtPrice)}</span>
                <span className="bg-red-500/15 text-red-400 text-xs font-semibold px-2 py-1 rounded">-{discount}%</span>
              </>
            )}
          </div>

          <p className="text-text-secondary text-sm leading-relaxed mb-6">{product.description}</p>

          {product.variants && (
            <div className="mb-6">
              <p className="text-text-primary font-medium text-sm mb-2">Variant</p>
              <div className="flex gap-2">
                {product.variants.map((v, i) => (
                  <button
                    key={v}
                    onClick={() => setSelectedVariant(i)}
                    className={cn(
                      "px-4 py-2 rounded-lg border text-sm font-medium transition-colors",
                      selectedVariant === i ? "bg-gold-gradient text-white border-transparent" : "border-border text-text-secondary hover:border-gold/50"
                    )}
                  >
                    {v}
                  </button>
                ))}
              </div>
            </div>
          )}

          <div className="flex items-center gap-4 mb-6">
            <div className="flex items-center border border-border rounded-lg">
              <button onClick={() => setQuantity(Math.max(1, quantity - 1))} className="w-10 h-10 flex items-center justify-center text-text-secondary hover:text-gold">
                <Minus className="w-4 h-4" />
              </button>
              <span className="w-12 text-center text-text-primary">{quantity}</span>
              <button onClick={() => setQuantity(quantity + 1)} className="w-10 h-10 flex items-center justify-center text-text-secondary hover:text-gold">
                <Plus className="w-4 h-4" />
              </button>
            </div>
            <button
              onClick={() => {
                addItem({ productId: product.id, slug: product.slug, title: product.title, price: product.price, compareAtPrice: product.compareAtPrice, image: product.images[0], quantity, variant: product.variants?.[selectedVariant] });
                addToast("Added to cart", "success");
              }}
              className="flex-1 bg-gold-gradient text-white py-3 rounded-lg font-semibold hover:opacity-90 transition-opacity flex items-center justify-center gap-2"
            >
              <ShoppingCart className="w-5 h-5" /> Add to Cart
            </button>
            <button
              onClick={() => { toggleWishlist(product.id); addToast(isWishlisted ? "Removed from wishlist" : "Added to wishlist", "info"); }}
              className="w-12 h-12 border border-border rounded-lg flex items-center justify-center hover:border-gold/50 transition-colors"
            >
              <Heart className={cn("w-5 h-5", isWishlisted ? "fill-gold text-gold" : "text-text-secondary")} />
            </button>
          </div>

          {/* Trust badges */}
          <div className="grid grid-cols-3 gap-3 mb-6">
            <div className="flex flex-col items-center gap-1 p-3 bg-bg-secondary rounded-lg">
              <Truck className="w-5 h-5 text-gold" />
              <span className="text-xs text-text-muted text-center">Free shipping over $75</span>
            </div>
            <div className="flex flex-col items-center gap-1 p-3 bg-bg-secondary rounded-lg">
              <RotateCcw className="w-5 h-5 text-gold" />
              <span className="text-xs text-text-muted text-center">7-day returns</span>
            </div>
            <div className="flex flex-col items-center gap-1 p-3 bg-bg-secondary rounded-lg">
              <ShieldCheck className="w-5 h-5 text-gold" />
              <span className="text-xs text-text-muted text-center">Secure checkout</span>
            </div>
          </div>

          {/* Features */}
          <div className="mb-6">
            <h3 className="text-text-primary font-semibold mb-3">Features</h3>
            <ul className="space-y-2">
              {product.features.map((f, i) => (
                <li key={i} className="flex items-center gap-2 text-sm text-text-secondary">
                  <Check className="w-4 h-4 text-gold flex-shrink-0" /> {f}
                </li>
              ))}
            </ul>
          </div>

          {/* Specs */}
          <div>
            <h3 className="text-text-primary font-semibold mb-3">Specifications</h3>
            <div className="grid grid-cols-2 gap-2">
              {Object.entries(product.specs).map(([key, val]) => (
                <div key={key} className="bg-bg-secondary rounded-lg p-3">
                  <p className="text-xs text-text-muted mb-1">{key}</p>
                  <p className="text-sm text-text-primary">{val}</p>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
