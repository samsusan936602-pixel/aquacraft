import type { Metadata } from "next";
import Link from "next/link";
import { PolicyPage, type PolicySection } from "@/components/policies/PolicyPage";

export const metadata: Metadata = {
  title: "Accessibility | AquaCraft",
  description:
    "AquaCraft’s commitment to an accessible aquascaping shopping and learning experience, including feedback and improvement practices.",
};

const sections: PolicySection[] = [
  {
    id: "commitment",
    title: "Our commitment",
    content: (
      <p>
        AquaCraft is committed to making its shopping and learning experience usable by people with diverse abilities,
        technologies, and ways of interacting. Accessibility is an ongoing practice that informs design, content,
        development, and testing.
      </p>
    ),
  },
  {
    id: "target",
    title: "Accessibility target",
    content: (
      <p>
        We use the Web Content Accessibility Guidelines (WCAG) 2.2 Level AA as our target. This is a statement of intent
        and ongoing work, not a claim that every page, state, or third-party integration already conforms completely.
      </p>
    ),
  },
  {
    id: "measures",
    title: "Measures we take",
    content: (
      <ul className="list-disc space-y-2 pl-5">
        <li>use semantic page structure, meaningful headings, labels, and link text;</li>
        <li>support keyboard navigation and visible focus indicators;</li>
        <li>maintain readable type, responsive layouts, and sufficient color contrast;</li>
        <li>provide text alternatives for meaningful images and accessible names for controls;</li>
        <li>avoid relying on color alone to communicate important information; and</li>
        <li>include accessibility checks in design review, development, and browser testing.</li>
      </ul>
    ),
  },
  {
    id: "third-parties",
    title: "Third-party content",
    content: (
      <p>
        Some future features, such as payment, maps, reviews, chat, or embedded media, may be provided by third parties.
        We will select and configure those services with accessibility in mind, but cannot control every part of an
        independently operated service. We welcome reports of barriers in those experiences.
      </p>
    ),
  },
  {
    id: "feedback",
    title: "Feedback and assistance",
    content: (
      <p>
        If you encounter an accessibility barrier or need information in another format, use our{" "}
        <Link href="/contact">Contact page</Link> or email <a href="mailto:support@carvontrade.com">support@carvontrade.com</a>.
        Include the page address, the problem, your browser or assistive technology if you are comfortable sharing it, and
        the format or assistance you need.
      </p>
    ),
  },
  {
    id: "improvement",
    title: "Ongoing improvement",
    content: (
      <p>
        We review feedback and update the storefront as products, content, standards, and technology change. Material
        known limitations will be documented here when identified, together with available alternatives where practical.
      </p>
    ),
  },
];

export default function AccessibilityPage() {
  return (
    <PolicyPage
      eyebrow="Inclusive experience"
      title="Accessibility"
      summary="AquaCraft aims to make aquascaping products and knowledge easier to reach, understand, and use."
      lastUpdated="July 23, 2026"
      sections={sections}
      relatedLinks={[
        { href: "/policies/privacy", label: "Privacy Policy" },
        { href: "/policies/terms", label: "Terms of Service" },
      ]}
    />
  );
}
