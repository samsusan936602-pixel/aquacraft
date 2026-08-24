# AquaCraft Policy Refresh Design

## Purpose

Create a launch-ready policy center for AquaCraft that matches the clarity and completeness of mature U.S. independent stores without claiming capabilities, services, or legal compliance that the current static storefront does not yet have.

This content is operational guidance for the storefront and is not a substitute for review by qualified legal counsel before launch.

## Confirmed Business Rules

- Brand: AquaCraft
- Positioning: aquascaping and aquarium lifestyle
- Business location: Colorado, USA
- Returns: requests must be started within 7 calendar days after delivery
- Shipping: Standard Shipping only
- Processing target: 1–2 business days
- Transit estimate: 2–5 business days after shipment
- Standard Shipping: free for orders over $75; otherwise $7.99
- Sales territory: United States only
- Order changes or cancellations: requested within one hour and only before fulfillment begins
- Legal entity name, mailing address, support email, and privacy email will be supplied during deployment

## Approach

Use one shared policy presentation component so every policy has the same heading hierarchy, last-updated label, readable line length, section navigation, policy cross-links, and contact callout.

Rewrite the four existing core policies:

1. Returns & Refunds
2. Shipping
3. Privacy
4. Terms of Service

Add two supporting pages:

5. Browser Storage & Cookies
6. Accessibility

Update the footer and FAQ so public promises are consistent with the policy pages. Do not publish fake contact details. Until deployment details are available, every support or privacy request points to the Contact page.

## Content Model

Each policy page exports its own Next.js metadata and renders through `PolicyPage`. A policy contains:

- eyebrow label
- title
- concise summary
- last-updated date
- optional notice box
- ordered sections with stable anchor IDs
- related-policy links
- contact callout

The shared component owns layout and accessibility. The individual page owns only policy-specific language.

## Policy Content

### Returns & Refunds

- Explain the 7-day request window and that the window begins on delivery.
- Require unused, uninstalled products in original packaging with proof of purchase.
- Exclude used, installed, damaged-after-delivery, final-sale, customized, and gift-card items.
- Require damaged, defective, or incorrect shipments to be reported within 48 hours with photos.
- State that AquaCraft pays return shipping only for verified damage, defect, or fulfillment error.
- State that customers pay return shipping for preference-based returns and that original shipping is non-refundable.
- State that eligible returns have no restocking fee.
- Explain inspection, original-payment-method refunds, 3–5 business-day processing, and additional bank posting time.
- Handle exchanges as a return followed by a separate new order.
- Keep the one-hour cancellation request window but clarify that cancellation is not guaranteed after fulfillment begins.

### Shipping

- Remove Express and Overnight entirely.
- Separate 1–2 business-day processing from 2–5 business-day estimated transit.
- Keep free Standard Shipping over $75 and $7.99 below the threshold.
- Explain business days, tracking, split shipments, address accuracy, delivery estimates, carrier delays, backorders, and cancellation/refund options for material delays.
- Explain the process for packages marked delivered, lost, damaged, or returned to sender.
- Avoid guaranteeing a delivery date.

### Privacy

- Describe information customers provide, transaction data created by future live commerce, and technical data.
- Describe sources, purposes, service-provider disclosures, retention, security, children’s privacy, and policy changes.
- Accurately describe the current static storefront: cart, account demo state, and wishlist are stored in the browser through local storage; no non-essential analytics or advertising trackers are currently installed.
- State that AquaCraft does not currently sell personal information or share it for cross-context behavioral advertising.
- Cover applicable Colorado and California rights: access, correction, deletion, portability, opt-out, appeal where applicable, authorized agents, verification, and non-discrimination.
- Explain recognition of legally required universal opt-out signals when relevant processing is introduced.
- Avoid claiming that the current form sends data or that payment data is already tokenized.
- Require the policy to be updated when checkout, payment, analytics, email, or support providers are connected.

### Terms of Service

- Replace all ModelForge references.
- Cover acceptance, eligibility, accounts, storefront use, products, pricing, availability, order acceptance, payment, taxes, shipping, returns, intellectual property, third-party links, prohibited conduct, disclaimers, limitation of liability, indemnification, governing law, severability, waiver, changes, and contact.
- Incorporate the Shipping and Returns policies by link.
- Preserve mandatory consumer rights.
- Do not add arbitration, class-action waiver, SMS terms, or California Proposition 65 language without counsel and matching operations.

### Browser Storage & Cookies

- Explain the difference between browser local storage and cookies.
- List `aquacraft-cart`, `aquacraft-auth`, and `aquacraft-wishlist`, their purposes, and their persistence.
- State that the current site does not use non-essential analytics or advertising cookies.
- Explain how a visitor can clear stored browser data and the resulting loss of saved cart, session, and wishlist state.
- Require disclosure and consent controls to be reassessed before new trackers are deployed.

### Accessibility

- Publish a good-faith commitment to accessible shopping.
- State WCAG 2.2 Level AA as the target, not a claim of complete conformance.
- Describe ongoing measures: semantic structure, keyboard access, contrast, text alternatives, and testing.
- Route accessibility feedback through the Contact page.
- Avoid guaranteeing that every third-party service is fully accessible.

## Visual Design

- Retain AquaCraft’s cream background, Ocean headings, Aqua accents, and Playfair/Inter typography.
- Use a restrained editorial layout: a compact hero, a two-column desktop layout with sticky “On this page” navigation, and a single readable column on mobile.
- Use a pale Aqua notice card for important operational limits.
- Use visible focus states and underlined inline links.
- Keep motion limited to the existing page entrance animation.

## Deployment Gate

Before production launch, the deployer must:

1. Add the legal entity name and any DBA relationship.
2. Add a real mailing address.
3. Add monitored support and privacy contact channels.
4. Replace or remove the demo phone number and demo email on Contact.
5. Connect the contact form or clearly label it unavailable.
6. Confirm shipping coverage for Alaska, Hawaii, territories, PO boxes, APO/FPO, and U.S. minor outlying islands.
7. Confirm the actual payment processor and payment methods.
8. Update Privacy and Browser Storage disclosures for analytics, advertising, email, checkout, fraud, and customer-support providers.
9. Add consent controls when required by the deployed tracking stack and target markets.
10. Obtain legal review of Returns, Privacy, and Terms.

## Verification

- Add a lightweight content-integrity test that rejects ModelForge references, fake email/phone details in policy/FAQ content, unsupported Express/Overnight promises, and return windows other than seven days.
- Run the content test, lint, and a production build.
- Manually verify policy navigation, mobile layout, anchors, focus styles, footer links, and FAQ consistency.
