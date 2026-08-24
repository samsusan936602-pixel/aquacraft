import { FAQAccordion } from "@/components/ui/FAQAccordion";
import { FadeIn } from "@/components/animations/FadeIn";

const faqs = [
  { category: "Orders", question: "Can I modify or cancel my order?", answer: "Submit a request through our Contact page within one hour after placing the order. We will try to help, but a change or cancellation is not guaranteed after fulfillment begins." },
  { category: "Shipping", question: "How long does shipping take?", answer: "Orders normally need 1–2 business days for processing. Standard Shipping is then estimated at 2–5 business days in transit. Carrier delivery dates are estimates, not guarantees." },
  { category: "Shipping", question: "Do you offer free shipping?", answer: "Yes. Orders over $75 qualify for free Standard Shipping to eligible addresses; otherwise Standard Shipping is $7.99." },
  { category: "Returns", question: "What is your return policy?", answer: "Start an eligible return request within 7 calendar days after delivery. Products must be unused, uninstalled, complete, and in their original packaging. See Returns & Refunds for exclusions and instructions." },
  { category: "Returns", question: "How do I start a return?", answer: "Use our Contact page with your order number, item, and reason before sending anything back. AquaCraft covers return shipping for verified damage, defect, or fulfillment error; customers pay return shipping for preference-based returns." },
  { category: "Products", question: "Are your tools rust-resistant?", answer: "Yes, all our aquascaping tools are made from premium stainless steel or titanium-coated steel, ensuring rust resistance in both freshwater and saltwater environments." },
  { category: "Products", question: "Can I use these tools for saltwater tanks?", answer: "Absolutely. Our stainless steel and titanium tools are safe for both freshwater and marine aquariums." },
  { category: "Products", question: "Do you sell live plants or fish?", answer: "No, we focus on tools, hardscape materials, and accessories. We do not sell live plants, fish, or other livestock." },
  { category: "Payment", question: "What payment methods do you accept?", answer: "We accept Visa, Mastercard, American Express, PayPal, Apple Pay, and Google Pay." },
  { category: "Account", question: "Do I need an account to order?", answer: "No, you can check out as a guest. However, creating an account lets you track orders, save favorites, and check out faster." },
];

export default function FAQPage() {
  return (
    <div className="container-custom py-20">
      <FadeIn className="text-center mb-12">
        <p className="text-aqua text-sm tracking-widest uppercase mb-2">Need Help?</p>
        <h1 className="font-display text-4xl md:text-5xl text-ocean">Frequently Asked Questions</h1>
      </FadeIn>
      <div className="max-w-3xl mx-auto">
        <FAQAccordion items={faqs} />
      </div>
    </div>
  );
}
