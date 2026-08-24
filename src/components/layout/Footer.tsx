"use client";

import { useState } from "react";
import Link from "next/link";
import { Send } from "lucide-react";
import { PaymentIcons } from "@/components/ui/PaymentIcons";
import { useToastStore } from "@/lib/store/toast";

const shopLinks = [
  { href: "/shop/aquascaping-tools", label: "Aquascaping Tools" },
  { href: "/shop/aquarium-cleaning", label: "Aquarium Cleaning" },
  { href: "/shop/tank-decoration", label: "Tank Decoration" },
  { href: "/shop/tank-organization", label: "Tank Organization" },
  { href: "/shop/feeding-accessories", label: "Feeding Accessories" },
];

const supportLinks = [
  { href: "/contact", label: "Contact Us" },
  { href: "/faq", label: "FAQ" },
  { href: "/policies/shipping", label: "Shipping" },
  { href: "/policies/returns", label: "Returns" },
  { href: "/policies/privacy", label: "Privacy" },
  { href: "/policies/cookies", label: "Cookies & Storage" },
  { href: "/policies/accessibility", label: "Accessibility" },
  { href: "/policies/terms", label: "Terms" },
];

const companyLinks = [
  { href: "/about", label: "About Us" },
  { href: "/learn", label: "Learn" },
  { href: "/learn/beginner-guide", label: "Beginner Guide" },
  { href: "/learn/tutorials", label: "Tutorials" },
  { href: "/learn/showcase", label: "Showcase" },
];

export function Footer() {
  const [email, setEmail] = useState("");
  const addToast = useToastStore((s) => s.addToast);

  const subscribe = (e: React.FormEvent) => {
    e.preventDefault();
    if (email) {
      addToast("Newsletter signup will be available when the store launches.", "info");
    }
  };

  return (
    <footer className="bg-bg-dark text-white border-t border-ocean mt-20">
      <div className="container-custom py-16">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-12 mb-12">
          <div>
            <h3 className="font-display text-2xl tracking-wide mb-4 text-white">
              Aqua<span className="text-aqua">Craft</span>
            </h3>
            <p className="text-gray-400 text-sm mb-4">
              Bring Nature Into Your Space. Premium aquascaping tools and aquarium accessories. Based in Colorado, USA.
            </p>
            <p className="text-gray-500 text-xs leading-5 mb-4">
              AquaCraft is operated by <span className="text-gray-300">CARVON TRADE LLC</span>.
            </p>
            <form onSubmit={subscribe} className="flex gap-2">
              <input
                type="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="Email address"
                aria-label="Email address for future newsletter signup"
                className="flex-1 bg-ocean-dark border border-ocean rounded-lg px-3 py-2 text-sm text-white placeholder:text-gray-500 focus:outline-none focus:border-aqua"
              />
              <button
                type="submit"
                aria-label="Check newsletter signup availability"
                className="bg-aqua-gradient text-white rounded-lg px-4 py-2 hover:opacity-90 transition-opacity"
              >
                <Send className="w-4 h-4" />
              </button>
            </form>
            <p className="mt-2 text-xs text-gray-500">Newsletter signup opens at launch.</p>
          </div>

          <div>
            <h4 className="text-white font-semibold mb-4">Shop</h4>
            <ul className="space-y-2">
              {shopLinks.map((link) => (
                <li key={link.href}>
                  <Link href={link.href} className="text-gray-400 hover:text-aqua transition-colors text-sm">
                    {link.label}
                  </Link>
                </li>
              ))}
            </ul>
          </div>

          <div>
            <h4 className="text-white font-semibold mb-4">Support</h4>
            <ul className="space-y-2">
              {supportLinks.map((link) => (
                <li key={link.href}>
                  <Link href={link.href} className="text-gray-400 hover:text-aqua transition-colors text-sm">
                    {link.label}
                  </Link>
                </li>
              ))}
            </ul>
          </div>

          <div>
            <h4 className="text-white font-semibold mb-4">Company</h4>
            <ul className="space-y-2">
              {companyLinks.map((link) => (
                <li key={link.href}>
                  <Link href={link.href} className="text-gray-400 hover:text-aqua transition-colors text-sm">
                    {link.label}
                  </Link>
                </li>
              ))}
            </ul>
          </div>
        </div>

        <div className="flex flex-col md:flex-row items-center justify-between gap-4 pt-8 border-t border-ocean">
          <PaymentIcons />
          <p className="text-gray-500 text-sm">
            &copy; {new Date().getFullYear()} AquaCraft, operated by CARVON TRADE LLC. All rights reserved.
          </p>
        </div>
      </div>
    </footer>
  );
}
