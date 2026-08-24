import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";

const read = (path) => readFileSync(new URL(`../${path}`, import.meta.url), "utf8");

const policyPaths = [
  "src/app/policies/returns/page.tsx",
  "src/app/policies/shipping/page.tsx",
  "src/app/policies/privacy/page.tsx",
  "src/app/policies/terms/page.tsx",
];

const policyCopy = policyPaths.map(read).join("\n");
const faqCopy = read("src/app/faq/page.tsx");
const footerCopy = read("src/components/layout/Footer.tsx");
const contactCopy = read("src/app/contact/page.tsx");
const publicCopy = [policyCopy, faqCopy, footerCopy, contactCopy].join("\n");
const shippingCopy = read("src/app/policies/shipping/page.tsx");
const returnsCopy = read("src/app/policies/returns/page.tsx");
const privacyCopy = read("src/app/policies/privacy/page.tsx");
const termsCopy = read("src/app/policies/terms/page.tsx");

test("public policy-related copy contains no legacy brand references", () => {
  assert.doesNotMatch(publicCopy, /ModelForge|modelforge/i);
});

test("policy, FAQ, and contact copy contains no demo contact details", () => {
  assert.doesNotMatch(
    publicCopy,
    /support@aquacraft\.com|privacy@aquacraft\.com|\+?1?\s*\(720\)\s*555-0142/i,
  );
});

test("shipping policy advertises Standard Shipping only", () => {
  assert.doesNotMatch(shippingCopy, /\bExpress\b|\bOvernight\b/);
  assert.match(shippingCopy, /Standard Shipping/i);
});

test("returns policy preserves the confirmed seven-day window", () => {
  assert.match(returnsCopy, /7[- ]day/i);
  assert.doesNotMatch(returnsCopy, /30[- ]day/i);
});

test("footer links to all supporting policy pages", () => {
  assert.match(footerCopy, /\/policies\/cookies/);
  assert.match(footerCopy, /\/policies\/accessibility/);
});

test("public legal and support details identify the operating company", () => {
  assert.match(footerCopy, /CARVON TRADE LLC/);
  assert.match(contactCopy, /support@carvontrade\.com/);
  assert.match(contactCopy, /406 South Jordan Pkwy Suite 100/);
  assert.match(termsCopy, /CARVON TRADE LLC/);
  assert.match(privacyCopy, /support@carvontrade\.com/);
});

test("public copy does not contain social-security-number formatted data", () => {
  assert.doesNotMatch(publicCopy, /\b\d{3}[- ]?\d{2}[- ]?\d{4}\b/);
});
