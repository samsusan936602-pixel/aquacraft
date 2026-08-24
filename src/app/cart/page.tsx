"use client";

import Link from "next/link";
import { Plus, Minus, Trash2, ShoppingBag, ArrowRight } from "lucide-react";
import { useCartStore } from "@/lib/store/cart";
import { useToastStore } from "@/lib/store/toast";
import { formatPrice } from "@/lib/utils/format";

export default function CartPage() {
  const { items, updateQuantity, removeItem, getSubtotal } = useCartStore();
  const addToast = useToastStore((s) => s.addToast);
  const subtotal = getSubtotal();
  const shipping = subtotal >= 75 || subtotal === 0 ? 0 : 7.99;
  const tax = subtotal * 0.075;
  const total = subtotal + shipping + tax;

  if (items.length === 0) {
    return (
      <div className="container-custom py-20 text-center">
        <ShoppingBag className="w-16 h-16 text-text-muted mx-auto mb-4" />
        <h1 className="font-display text-3xl tracking-wider mb-3">YOUR CART IS EMPTY</h1>
        <p className="text-text-muted mb-6">Browse our products and start building.</p>
        <Link href="/shop" className="inline-flex items-center gap-2 bg-gold-gradient text-white px-8 py-3 rounded-lg font-semibold">
          Shop Now <ArrowRight className="w-4 h-4" />
        </Link>
      </div>
    );
  }

  return (
    <div className="container-custom py-10">
      <h1 className="font-display text-4xl tracking-wider mb-8">SHOPPING CART</h1>
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        <div className="lg:col-span-2 space-y-4">
          {items.map((item) => (
            <div key={item.id} className="flex gap-4 bg-bg-secondary rounded-xl p-4">
              {/* eslint-disable-next-line @next/next/no-img-element */}
              <img src={item.image} alt={item.title} className="w-24 h-24 rounded-lg object-cover flex-shrink-0" />
              <div className="flex-1">
                <div className="flex justify-between mb-1">
                  <h3 className="text-text-primary font-medium">{item.title}</h3>
                  <button onClick={() => { removeItem(item.id); addToast("Item removed", "info"); }} className="text-text-muted hover:text-red-400">
                    <Trash2 className="w-4 h-4" />
                  </button>
                </div>
                {item.variant && <p className="text-xs text-text-muted mb-2">{item.variant}</p>}
                <div className="flex items-center justify-between">
                  <div className="flex items-center border border-border rounded-lg">
                    <button onClick={() => updateQuantity(item.id, item.quantity - 1)} className="w-8 h-8 flex items-center justify-center text-text-secondary hover:text-gold">
                      <Minus className="w-3 h-3" />
                    </button>
                    <span className="w-8 text-center text-sm">{item.quantity}</span>
                    <button onClick={() => updateQuantity(item.id, item.quantity + 1)} className="w-8 h-8 flex items-center justify-center text-text-secondary hover:text-gold">
                      <Plus className="w-3 h-3" />
                    </button>
                  </div>
                  <span className="text-gold font-semibold">{formatPrice(item.price * item.quantity)}</span>
                </div>
              </div>
            </div>
          ))}
        </div>

        <div className="bg-bg-secondary rounded-xl p-6 h-fit space-y-4">
          <h2 className="font-display text-xl tracking-wider">ORDER SUMMARY</h2>
          <div className="space-y-2 text-sm">
            <div className="flex justify-between"><span className="text-text-muted">Subtotal</span><span className="text-text-primary">{formatPrice(subtotal)}</span></div>
            <div className="flex justify-between"><span className="text-text-muted">Shipping</span><span className="text-text-primary">{shipping === 0 ? "Free" : formatPrice(shipping)}</span></div>
            <div className="flex justify-between"><span className="text-text-muted">Tax (7.5%)</span><span className="text-text-primary">{formatPrice(tax)}</span></div>
            <div className="border-t border-border pt-2 flex justify-between"><span className="text-text-primary font-semibold">Total</span><span className="text-gold font-bold text-lg">{formatPrice(total)}</span></div>
          </div>
          <Link href="/checkout" className="block w-full bg-gold-gradient text-white text-center py-3 rounded-lg font-semibold hover:opacity-90 transition-opacity">
            Proceed to Checkout
          </Link>
        </div>
      </div>
    </div>
  );
}
