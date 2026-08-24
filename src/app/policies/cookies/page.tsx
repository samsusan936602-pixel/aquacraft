import type { Metadata } from "next";
import Link from "next/link";
import { PolicyPage, type PolicySection } from "@/components/policies/PolicyPage";

export const metadata: Metadata = {
  title: "Browser Storage & Cookies | AquaCraft",
  description:
    "Learn how the AquaCraft preview uses browser local storage for cart, local account state, and wishlist features.",
};

const sections: PolicySection[] = [
  {
    id: "difference",
    title: "Cookies and local storage",
    content: (
      <p>
        Cookies are small values a website can ask a browser to send with later web requests. Local storage is a separate
        browser feature that keeps data on your device for a website to read. The current AquaCraft preview uses local
        storage for requested shopping features; it does not currently use non-essential analytics or advertising cookies.
      </p>
    ),
  },
  {
    id: "items",
    title: "What this site stores",
    content: (
      <div className="overflow-x-auto rounded-xl border border-border">
        <table className="w-full min-w-[620px] text-left text-sm">
          <thead className="bg-ocean text-white">
            <tr>
              <th className="px-4 py-3 font-semibold">Local storage key</th>
              <th className="px-4 py-3 font-semibold">Purpose</th>
              <th className="px-4 py-3 font-semibold">Duration</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-border bg-white">
            <tr>
              <td className="px-4 py-4 font-mono text-xs text-text-primary">aquacraft-cart</td>
              <td className="px-4 py-4">Keeps products placed in the cart.</td>
              <td className="px-4 py-4">Until you clear it or browser site data.</td>
            </tr>
            <tr>
              <td className="px-4 py-4 font-mono text-xs text-text-primary">aquacraft-auth</td>
              <td className="px-4 py-4">Keeps local demo account and session state.</td>
              <td className="px-4 py-4">Until you sign out, clear it, or clear browser site data.</td>
            </tr>
            <tr>
              <td className="px-4 py-4 font-mono text-xs text-text-primary">aquacraft-wishlist</td>
              <td className="px-4 py-4">Keeps products saved as favorites.</td>
              <td className="px-4 py-4">Until you clear it or browser site data.</td>
            </tr>
          </tbody>
        </table>
      </div>
    ),
  },
  {
    id: "choices",
    title: "Your choices",
    content: (
      <>
        <p>
          You can remove this information through your browser&apos;s controls for cookies and site data. Browser menu
          names vary; look for Privacy, Site Data, Storage, or Clear Browsing Data and select the AquaCraft site.
        </p>
        <p>
          Clearing local storage removes the saved cart, local demo session, and wishlist from that browser and device.
          Blocking required browser storage may prevent those features from working as expected.
        </p>
      </>
    ),
  },
  {
    id: "tracking",
    title: "Analytics and advertising",
    content: (
      <p>
        The current preview does not install non-essential analytics or advertising trackers. Before any such technology
        is deployed, AquaCraft will identify the provider and purpose, update this notice and the{" "}
        <Link href="/policies/privacy">Privacy Policy</Link>, and implement consent or opt-out controls where required.
      </p>
    ),
  },
  {
    id: "changes",
    title: "Changes to browser storage",
    content: (
      <p>
        The live storefront may need essential technologies for security, checkout, fraud prevention, load balancing, or
        account authentication. This page will be updated with the actual technology categories and providers before those
        services are enabled.
      </p>
    ),
  },
];

export default function CookiesPolicyPage() {
  return (
    <PolicyPage
      eyebrow="Browser choices"
      title="Browser Storage & Cookies"
      summary="A plain-language inventory of the browser data used by the current static AquaCraft storefront."
      lastUpdated="July 23, 2026"
      notice={
        <p>
          <strong>No advertising trackers:</strong> The current preview uses three local-storage entries for shopping
          features and does not install non-essential analytics or advertising cookies.
        </p>
      }
      sections={sections}
      relatedLinks={[
        { href: "/policies/privacy", label: "Privacy Policy" },
        { href: "/policies/terms", label: "Terms of Service" },
      ]}
    />
  );
}
