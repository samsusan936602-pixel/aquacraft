import type { Metadata } from "next";
import Link from "next/link";
import { PolicyPage, type PolicySection } from "@/components/policies/PolicyPage";

export const metadata: Metadata = {
  title: "Shipping Policy | AquaCraft",
  description:
    "Review AquaCraft Standard Shipping costs, order processing, estimated transit, tracking, delays, and delivery issue guidance.",
};

const sections: PolicySection[] = [
  {
    id: "shipping-service",
    title: "Standard Shipping",
    content: (
      <div className="overflow-x-auto rounded-xl border border-border">
        <table className="w-full min-w-[520px] text-left text-sm">
          <thead className="bg-ocean text-white">
            <tr>
              <th className="px-4 py-3 font-semibold">Service</th>
              <th className="px-4 py-3 font-semibold">Cost</th>
              <th className="px-4 py-3 font-semibold">Estimated transit</th>
            </tr>
          </thead>
          <tbody className="bg-white">
            <tr>
              <td className="px-4 py-4 font-medium text-text-primary">Standard Shipping</td>
              <td className="px-4 py-4">Free over $75; otherwise $7.99</td>
              <td className="px-4 py-4">2–5 business days after shipment</td>
            </tr>
          </tbody>
        </table>
      </div>
    ),
  },
  {
    id: "processing",
    title: "Order processing",
    content: (
      <p>
        Orders are normally prepared within <strong>1–2 business days</strong>. Weekends and U.S. federal holidays are
        not business days. Processing time is separate from carrier transit time and may be longer during product
        launches, high-volume periods, or when an item is temporarily unavailable.
      </p>
    ),
  },
  {
    id: "estimates",
    title: "Delivery estimates",
    content: (
      <p>
        Transit estimates begin when the carrier accepts the package. They are estimates, not guaranteed delivery dates.
        Weather, holidays, destination access, carrier capacity, and events outside AquaCraft&apos;s reasonable control
        may cause delays. We ship from Colorado, USA.
      </p>
    ),
  },
  {
    id: "destinations",
    title: "Where we ship",
    content: (
      <>
        <p>
          The current launch plan is Standard Shipping to eligible addresses in the contiguous United States. We do not
          ship internationally.
        </p>
        <p>
          Availability for Alaska, Hawaii, U.S. territories, PO boxes, APO/FPO addresses, and other special destinations
          will be confirmed at live checkout before launch. If checkout does not accept an address, we cannot ship to it.
        </p>
      </>
    ),
  },
  {
    id: "tracking",
    title: "Tracking and split shipments",
    content: (
      <p>
        When a live order ships, we will send tracking information using the contact details supplied at checkout. An
        order may arrive in more than one package; each package may have a separate tracking number and delivery date.
      </p>
    ),
  },
  {
    id: "address",
    title: "Address accuracy and changes",
    content: (
      <p>
        Review the shipping address before placing an order. Submit corrections through our{" "}
        <Link href="/contact">Contact page</Link> within one hour. We cannot guarantee an update after fulfillment begins
        and are not responsible for delays or loss caused by an address supplied incorrectly, except where required by law.
      </p>
    ),
  },
  {
    id: "delays",
    title: "Delays and backorders",
    content: (
      <p>
        If we cannot ship within the stated timeframe, we will provide a revised estimate and, when required, ask whether
        you agree to the delay. You may cancel an unshipped order for a full refund instead of accepting a material delay.
        We will not substitute a different product without your agreement.
      </p>
    ),
  },
  {
    id: "delivery-problems",
    title: "Lost, damaged, or marked-delivered packages",
    content: (
      <>
        <p>
          For a package marked delivered but not found, check the delivery location, household members, nearby neighbors,
          and carrier notice, then allow one additional business day because carrier scans can occur early. If it remains
          missing, contact the carrier and AquaCraft promptly.
        </p>
        <p>
          Report shipping damage or a package that stops moving through our <Link href="/contact">Contact page</Link>.
          Keep all packaging and provide the order number, tracking number, and photos where relevant so we can investigate.
        </p>
      </>
    ),
  },
  {
    id: "returned-to-sender",
    title: "Packages returned to sender",
    content: (
      <p>
        If a package is returned because of an invalid address, refusal, or repeated unsuccessful delivery, we will
        contact you after it reaches us. Additional shipping charges may apply to resend it. If an eligible refund is
        requested instead, original shipping charges may be deducted unless the return resulted from our error.
      </p>
    ),
  },
];

export default function ShippingPolicyPage() {
  return (
    <PolicyPage
      eyebrow="Delivery"
      title="Shipping Policy"
      summary="AquaCraft offers one clear Standard Shipping service, with processing and carrier transit shown separately."
      lastUpdated="July 23, 2026"
      notice={
        <p>
          <strong>Timing at a glance:</strong> allow 1–2 business days for processing, followed by an estimated 2–5
          business days in transit. Delivery dates are not guaranteed.
        </p>
      }
      sections={sections}
      relatedLinks={[
        { href: "/policies/returns", label: "Returns & Refunds" },
        { href: "/policies/terms", label: "Terms of Service" },
      ]}
    />
  );
}
