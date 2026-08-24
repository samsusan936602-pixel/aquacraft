"use client";

import { AnimatePresence, motion } from "framer-motion";
import Link from "next/link";
import { X, Plus, Minus, Trash2, ShoppingBag } from "lucide-react";
import { useCartStore } from "@/lib/store/cart";
import { useToastStore } from "@/lib/store/toast";
import { formatPrice } from "@/lib/utils/format";
import { PaymentIcons } from "@/components/ui/PaymentIcons";

const FREE_SHIPPING_THRESHOLD = 75;

export function CartDrawer() {
  const { isOpen, closeCart, items, updateQuantity, removeItem, getSubtotal } = useCartStore();
  const addToast = useToastStore((s) => s.addToast);
  const subtotal = getSubtotal();
  const remaining = Math.max(0, FREE_SHIPPING_THRESHOLD - subtotal);
  const progress = Math.min(100, (subtotal / FREE_SHIPPING_THRESHOLD) * 100);

  return (
    <AnimatePresence>
      {isOpen && (
        <>
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            onClick={closeCart}
            className="fixed inset-0 bg-black/60 z-[60]"
          />
          <motion.div
            initial={{ x: "100%" }}
            animate={{ x: 0 }}
            exit={{ x: "100%" }}
            transition={{ type: "tween", duration: 0.3 }}
            className="fixed top-0 right-0 bottom-0 w-full max-w-md bg-bg-secondary z-[70] flex flex-col"
          >
            <div className="flex items-center justify-between p-5 border-b border-border">
              <h2 className="font-display text-xl tracking-wider">YOUR CART</h2>
              <button onClick={closeCart} className="text-text-muted hover:text-text-primary">
                <X className="w-5 h-5" />
              </button>
            </div>

            {remaining > 0 && (
              <div className="px-5 py-3 bg-bg-elevated">
                <p className="text-xs text-text-secondary mb-2">
                  Add <span className="text-gold font-semibold">{formatPrice(remaining)}</span> for FREE shipping
                </p>
                <div className="h-1.5 bg-border rounded-full overflow-hidden">
                  <div className="h-full bg-gold-gradient" style={{ width: `${progress}%` }} />
                </div>
              </div>
            )}
            {remaining === 0 && items.length > 0 && (
              <div className="px-5 py-3 bg-green-500/10">
                <p className="text-xs text-green-400 font-medium">You qualify for FREE shipping!</p>
              </div>
            )}

            {items.length === 0 ? (
              <div className="flex-1 flex flex-col items-center justify-center gap-4 p-8">
                <ShoppingBag className="w-12 h-12 text-text-muted" />
                <p className="text-text-muted">Your cart is empty</p>
                <Link
                  href="/shop"
                  onClick={closeCart}
                  className="bg-gold-gradient text-white px-6 py-2.5 rounded-lg text-sm font-semibold"
                >
                  Browse Products
                </Link>
              </div>
            ) : (
              <div className="flex-1 overflow-y-auto p-5 space-y-4">
                {items.map((item) => (
                  <div key={item.id} className="flex gap-3 bg-bg-elevated rounded-lg p-3">
                    {/* eslint-disable-next-line @next/next/no-img-element */}
                    <img
                      src={item.image}
                      alt={item.title}
                      className="w-16 h-16 rounded-md object-cover flex-shrink-0"
                    />
                    <div className="flex-1 min-w-0">
                      <h3 className="text-sm text-text-primary truncate">{item.title}</h3>
                      {item.variant && <p className="text-xs text-text-muted">{item.variant}</p>}
                      <p className="text-sm text-gold font-semibold mt-1">{formatPrice(item.price)}</p>
                      <div className="flex items-center gap-2 mt-2">
                        <button
                          onClick={() => updateQuantity(item.id, item.quantity - 1)}
                          className="w-6 h-6 flex items-center justify-center border border-border rounded text-text-secondary hover:border-gold/50"
                        >
                          <Minus className="w-3 h-3" />
                        </button>
                        <span className="text-sm text-text-primary w-6 text-center">{item.quantity}</span>
                        <button
                          onClick={() => updateQuantity(item.id, item.quantity + 1)}
                          className="w-6 h-6 flex items-center justify-center border border-border rounded text-text-secondary hover:border-gold/50"
                        >
                          <Plus className="w-3 h-3" />
                        </button>
                        <button
                          onClick={() => { removeItem(item.id); addToast("Item removed", "info"); }}
                          className="ml-auto text-text-muted hover:text-red-400"
                        >
                          <Trash2 className="w-4 h-4" />
                        </button>
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            )}

            {items.length > 0 && (
              <div className="p-5 border-t border-border space-y-4">
                <div className="flex items-center justify-between">
                  <span className="text-text-secondary">Subtotal</span>
                  <span className="text-text-primary font-semibold text-lg">{formatPrice(subtotal)}</span>
                </div>
                <Link
                  href="/checkout"
                  onClick={closeCart}
                  className="block w-full bg-gold-gradient text-white text-center py-3 rounded-lg font-semibold hover:opacity-90 transition-opacity"
                >
                  Checkout
                </Link>
                <Link
                  href="/cart"
                  onClick={closeCart}
                  className="block w-full text-center text-text-secondary hover:text-gold transition-colors text-sm"
                >
                  View Cart
                </Link>
                <div className="flex justify-center pt-2">
                  <PaymentIcons />
                </div>
              </div>
            )}
          </motion.div>
        </>
      )}
    </AnimatePresence>
  );
}
