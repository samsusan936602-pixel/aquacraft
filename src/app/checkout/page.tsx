"use client";

import { useState } from "react";
import { Check, CreditCard, Truck, User, Package } from "lucide-react";
import { useCartStore } from "@/lib/store/cart";
import { useToastStore } from "@/lib/store/toast";
import { formatPrice } from "@/lib/utils/format";
import { Input } from "@/components/ui/Input";
import { Button } from "@/components/ui/Button";
import { PaymentIcons } from "@/components/ui/PaymentIcons";
import { cn } from "@/lib/utils/cn";

const steps = ["Info", "Shipping", "Payment", "Confirm"];

export default function CheckoutPage() {
  const [step, setStep] = useState(0);
  const [complete, setComplete] = useState(false);
  const { items, getSubtotal, clearCart } = useCartStore();
  const addToast = useToastStore((s) => s.addToast);
  const subtotal = getSubtotal();
  const shipping = subtotal >= 75 ? 0 : 7.99;
  const tax = subtotal * 0.075;
  const total = subtotal + shipping + tax;

  if (complete) {
    return (
      <div className="container-custom py-20 text-center">
        <div className="w-20 h-20 rounded-full bg-green-500/15 flex items-center justify-center mx-auto mb-6">
          <Check className="w-10 h-10 text-green-400" />
        </div>
        <h1 className="font-display text-4xl tracking-wider mb-3">ORDER COMPLETE</h1>
        <p className="text-text-secondary mb-6">Thank you for your purchase! A confirmation email is on its way.</p>
        <a href="/" className="inline-flex bg-gold-gradient text-white px-8 py-3 rounded-lg font-semibold">Back to Home</a>
      </div>
    );
  }

  const next = () => {
    if (step < 3) setStep(step + 1);
    else {
      clearCart();
      setComplete(true);
      addToast("Order placed successfully!", "success");
    }
  };

  const stepIcons = [User, Truck, CreditCard, Package];

  return (
    <div className="container-custom py-10">
      <h1 className="font-display text-4xl tracking-wider mb-8 text-center">CHECKOUT</h1>

      <div className="flex items-center justify-center mb-10">
        {steps.map((s, i) => (
          <div key={s} className="flex items-center">
            <div className={cn("flex items-center gap-2", i <= step ? "text-gold" : "text-text-muted")}>
              <div className={cn("w-8 h-8 rounded-full flex items-center justify-center border-2", i <= step ? "border-gold bg-gold/10" : "border-border")}>
                {i < step ? <Check className="w-4 h-4" /> : (() => { const Icon = stepIcons[i]; return <Icon className="w-4 h-4" />; })()}
              </div>
              <span className="text-sm font-medium hidden sm:block">{s}</span>
            </div>
            {i < steps.length - 1 && <div className={cn("w-8 sm:w-16 h-0.5 mx-2", i < step ? "bg-gold" : "bg-border")} />}
          </div>
        ))}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        <div className="lg:col-span-2 bg-bg-secondary rounded-xl p-6">
          {step === 0 && (
            <div className="space-y-4">
              <h2 className="font-display text-xl tracking-wider mb-4">CONTACT INFO</h2>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <Input label="First Name" required />
                <Input label="Last Name" required />
              </div>
              <Input label="Email" type="email" required />
              <Input label="Phone" required />
            </div>
          )}
          {step === 1 && (
            <div className="space-y-4">
              <h2 className="font-display text-xl tracking-wider mb-4">SHIPPING ADDRESS</h2>
              <Input label="Street Address" required />
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <Input label="City" required />
                <Input label="State" required />
              </div>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <Input label="ZIP Code" required />
                <Input label="Country" defaultValue="United States" required />
              </div>
            </div>
          )}
          {step === 2 && (
            <div className="space-y-4">
              <h2 className="font-display text-xl tracking-wider mb-4">PAYMENT METHOD</h2>
              <Input label="Card Number" placeholder="1234 5678 9012 3456" required />
              <div className="grid grid-cols-2 gap-4">
                <Input label="Expiry" placeholder="MM/YY" required />
                <Input label="CVC" placeholder="123" required />
              </div>
              <Input label="Name on Card" required />
              <PaymentIcons className="pt-2" />
            </div>
          )}
          {step === 3 && (
            <div className="space-y-4">
              <h2 className="font-display text-xl tracking-wider mb-4">REVIEW &amp; CONFIRM</h2>
              <div className="space-y-2">
                {items.map((item) => (
                  <div key={item.id} className="flex justify-between text-sm">
                    <span className="text-text-secondary">{item.title} x{item.quantity}</span>
                    <span className="text-text-primary">{formatPrice(item.price * item.quantity)}</span>
                  </div>
                ))}
              </div>
              <p className="text-text-muted text-sm pt-4">By placing this order, you agree to our Terms of Service and Privacy Policy.</p>
            </div>
          )}
          <div className="flex justify-between mt-6">
            {step > 0 ? <Button variant="outline" onClick={() => setStep(step - 1)}>Back</Button> : <span />}
            <Button onClick={next}>{step === 3 ? "Place Order" : "Continue"}</Button>
          </div>
        </div>

        <div className="bg-bg-secondary rounded-xl p-6 h-fit space-y-4">
          <h2 className="font-display text-xl tracking-wider">SUMMARY</h2>
          <div className="space-y-2 text-sm">
            <div className="flex justify-between"><span className="text-text-muted">Subtotal</span><span className="text-text-primary">{formatPrice(subtotal)}</span></div>
            <div className="flex justify-between"><span className="text-text-muted">Shipping</span><span className="text-text-primary">{shipping === 0 ? "Free" : formatPrice(shipping)}</span></div>
            <div className="flex justify-between"><span className="text-text-muted">Tax (7.5%)</span><span className="text-text-primary">{formatPrice(tax)}</span></div>
            <div className="border-t border-border pt-2 flex justify-between"><span className="text-text-primary font-semibold">Total</span><span className="text-gold font-bold text-lg">{formatPrice(total)}</span></div>
          </div>
        </div>
      </div>
    </div>
  );
}
