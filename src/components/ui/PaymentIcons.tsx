import { cn } from "@/lib/utils/cn";

const paymentMethods = [
  { name: "Visa", src: "/images/payments/visa.svg" },
  { name: "Mastercard", src: "/images/payments/mastercard.svg" },
  { name: "American Express", src: "/images/payments/amex.svg" },
  { name: "PayPal", src: "/images/payments/paypal.svg" },
  { name: "Apple Pay", src: "/images/payments/apple-pay.svg" },
  { name: "Google Pay", src: "/images/payments/google-pay.svg" },
] as const;

export function PaymentIcons({ className }: { className?: string }) {
  return (
    <div
      role="list"
      aria-label="Accepted payment methods"
      className={cn("flex flex-wrap items-center gap-2", className)}
    >
      {paymentMethods.map((method) => (
        <span
          key={method.name}
          role="listitem"
          title={method.name}
          className="flex h-8 w-12 items-center justify-center rounded-md border border-slate-200 bg-white px-1.5 shadow-sm"
        >
          {/* eslint-disable-next-line @next/next/no-img-element */}
          <img
            src={method.src}
            alt={method.name}
            className="max-h-5 max-w-full object-contain"
          />
        </span>
      ))}
    </div>
  );
}
