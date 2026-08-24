import type { Metadata } from "next";
import Link from "next/link";
import { PolicyPage, type PolicySection } from "@/components/policies/PolicyPage";

export const metadata: Metadata = {
  title: "Returns & Refunds | AquaCraft",
  description:
    "AquaCraft accepts eligible return requests started within 7 calendar days after delivery. Review eligibility, shipping, refund, and cancellation details.",
};

const sections: PolicySection[] = [
  {
    id: "return-window",
    title: "7-day return window",
    content: (
      <p>
        You may request a return within <strong>7 calendar days after the carrier marks your order delivered</strong>.
        A request submitted after that window is not eligible unless required by applicable law. Starting a request
        does not by itself approve the return; AquaCraft must confirm eligibility and provide return instructions.
      </p>
    ),
  },
  {
    id: "eligibility",
    title: "Return eligibility",
    content: (
      <>
        <p>An item is eligible when it is:</p>
        <ul className="list-disc space-y-2 pl-5">
          <li>unused, uninstalled, and in the condition in which it arrived;</li>
          <li>complete with its original packaging, accessories, manuals, and included parts;</li>
          <li>accompanied by the order number or other proof of purchase; and</li>
          <li>packed securely so it is not damaged during return transit.</li>
        </ul>
        <p>We may reduce or deny a refund when an item is returned incomplete, used, installed, or damaged after delivery.</p>
      </>
    ),
  },
  {
    id: "non-returnable",
    title: "Non-returnable items",
    content: (
      <p>
        Used or installed products, items damaged after delivery, customized items, gift cards, and products marked
        “final sale” are not returnable, except where the item arrived damaged, defective, or incorrect or where
        applicable law requires otherwise.
      </p>
    ),
  },
  {
    id: "order-problems",
    title: "Damaged, defective, or incorrect items",
    content: (
      <p>
        Inspect your order promptly. Report visible shipping damage, a suspected defect, missing contents, or an
        incorrect item through our <Link href="/contact">Contact page</Link> within <strong>48 hours after delivery</strong>.
        Include the order number and clear photos of the item, packaging, shipping label, and damage or error. After
        verification, we will provide an appropriate replacement, refund, or prepaid return method at no cost to you.
        This reporting period does not limit any non-waivable warranty or consumer right.
      </p>
    ),
  },
  {
    id: "start-return",
    title: "How to start a return",
    content: (
      <ol className="list-decimal space-y-2 pl-5">
        <li>Submit a request through the <Link href="/contact">Contact page</Link> within the applicable window.</li>
        <li>Provide your order number, the item you wish to return, and the reason for the request.</li>
        <li>Wait for eligibility confirmation and the return address before shipping anything.</li>
        <li>Use a trackable shipping service and keep the receipt until the return is resolved.</li>
      </ol>
    ),
  },
  {
    id: "shipping-costs",
    title: "Return shipping and fees",
    content: (
      <>
        <p>
          AquaCraft pays reasonable return shipping for a verified defect, shipping damage, or fulfillment error.
          For preference-based returns—including a change of mind, an accidental order, or an unsuitable size—the
          customer is responsible for return shipping.
        </p>
        <p>
          Original shipping charges are non-refundable unless the return results from our verified error or applicable
          law requires a refund. We do not charge a restocking fee for an eligible item returned in the required condition.
        </p>
      </>
    ),
  },
  {
    id: "refunds",
    title: "Refunds",
    content: (
      <>
        <p>
          We will inspect the return and notify you of approval or any issue. Approved refunds are sent to the original
          payment method within <strong>3–5 business days</strong> after inspection. Your bank or payment provider may
          need additional time to post the credit.
        </p>
        <p>
          If a return arrives without authorization, cannot be identified, or does not meet the eligibility rules, we
          may be unable to issue a refund. Any mandatory rights under applicable law remain unaffected.
        </p>
      </>
    ),
  },
  {
    id: "exchanges",
    title: "Exchanges",
    content: (
      <p>
        We do not process direct product exchanges. To obtain a different item, start an eligible return and place a
        separate new order. This avoids inventory being held while a return is in transit.
      </p>
    ),
  },
  {
    id: "cancellations",
    title: "Order changes and cancellations",
    content: (
      <p>
        Submit a change or cancellation request through our <Link href="/contact">Contact page</Link> within one hour
        after placing the order. We will try to help, but cannot guarantee changes or cancellation once fulfillment has
        begun. A shipped order must follow this return policy.
      </p>
    ),
  },
];

export default function ReturnsPolicyPage() {
  return (
    <PolicyPage
      eyebrow="Customer care"
      title="Returns & Refunds"
      summary="A clear seven-day process for eligible unused products, with separate protection when an order arrives damaged, defective, or incorrect."
      lastUpdated="July 23, 2026"
      notice={
        <p>
          <strong>Start within 7 days:</strong> Contact us within seven calendar days after delivery before sending an
          item back. Unauthorized returns may not be accepted.
        </p>
      }
      sections={sections}
      relatedLinks={[
        { href: "/policies/shipping", label: "Shipping Policy" },
        { href: "/policies/terms", label: "Terms of Service" },
      ]}
    />
  );
}
