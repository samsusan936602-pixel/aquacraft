# AquaCraft Policy Refresh Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Deliver a consistent, launch-ready AquaCraft policy center with truthful storefront commitments, complete supporting disclosures, and an explicit deployment legal-information checklist.

**Architecture:** A shared server-rendered `PolicyPage` component owns policy layout, anchors, related links, and contact treatment. Six route pages own their policy copy and metadata; a Node content-integrity test prevents old-brand, fake-contact, shipping-service, and return-window regressions.

**Tech Stack:** Next.js 14 App Router, React 18, TypeScript 5.5, Tailwind CSS 3.4, Node.js built-in test runner

---

## File Structure

- Create `src/components/policies/PolicyPage.tsx`: shared policy layout and typed content model.
- Modify `src/app/policies/returns/page.tsx`: complete 7-day returns and refunds policy.
- Modify `src/app/policies/shipping/page.tsx`: Standard Shipping-only policy.
- Modify `src/app/policies/privacy/page.tsx`: truthful current-state privacy disclosure and state rights.
- Modify `src/app/policies/terms/page.tsx`: complete AquaCraft terms.
- Create `src/app/policies/cookies/page.tsx`: browser storage and cookie disclosure.
- Create `src/app/policies/accessibility/page.tsx`: accessibility commitment.
- Modify `src/components/layout/Footer.tsx`: expose all six policies.
- Modify `src/app/faq/page.tsx`: align cancellation, shipping, and returns answers.
- Modify `src/app/contact/page.tsx`: remove demo email and 555 phone until deployment details exist.
- Create `tests/policies-content.mjs`: content-integrity tests.
- Modify `package.json`: add `test:policies`.
- Create `docs/deployment-policy-checklist.md`: exact launch gate for real business and provider details.

### Task 1: Add policy regression tests

**Files:**
- Create: `tests/policies-content.mjs`
- Modify: `package.json`

- [ ] **Step 1: Write a failing content-integrity test**

Create a Node test that reads the policy pages, FAQ, Footer, and Contact page. Assert:

```js
assert.doesNotMatch(publicCopy, /ModelForge|modelforge/i);
assert.doesNotMatch(policyAndFaqCopy, /support@aquacraft\.com|privacy@aquacraft\.com|\(720\) 555-0142/i);
assert.doesNotMatch(shippingCopy, /\bExpress\b|\bOvernight\b/);
assert.match(returnsCopy, /7[- ]day/i);
assert.match(footerCopy, /\/policies\/cookies/);
assert.match(footerCopy, /\/policies\/accessibility/);
```

- [ ] **Step 2: Add the exact test command**

Add to `package.json`:

```json
"test:policies": "node --test tests/policies-content.mjs"
```

- [ ] **Step 3: Run the test and confirm the old content fails**

Run:

```powershell
npm run test:policies
```

Expected: FAIL because old ModelForge references, unsupported shipping methods, fake contact details, and missing footer links are still present.

### Task 2: Build the shared policy layout

**Files:**
- Create: `src/components/policies/PolicyPage.tsx`

- [ ] **Step 1: Define the typed content model**

Implement:

```ts
export interface PolicySection {
  id: string;
  title: string;
  content: React.ReactNode;
}

interface PolicyPageProps {
  eyebrow: string;
  title: string;
  summary: string;
  lastUpdated: string;
  sections: PolicySection[];
  notice?: React.ReactNode;
  relatedLinks: Array<{ href: string; label: string }>;
}
```

- [ ] **Step 2: Implement accessible layout behavior**

Render:

- a cream-background page header with Ocean title and Aqua eyebrow
- “Last updated: July 23, 2026”
- optional notice card
- desktop sticky “On this page” anchor navigation
- semantic `<article>` and `<section id>` elements
- related-policy link cards
- a `/contact` support callout without an email address

- [ ] **Step 3: Run TypeScript validation**

Run:

```powershell
npx tsc --noEmit
```

Expected: PASS.

### Task 3: Rewrite Returns and Shipping

**Files:**
- Modify: `src/app/policies/returns/page.tsx`
- Modify: `src/app/policies/shipping/page.tsx`

- [ ] **Step 1: Implement Returns metadata and sections**

Add `Metadata` with title “Returns & Refunds | AquaCraft” and a description that states the 7-day request window.

Implement sections for:

```text
7-day window
Return eligibility
Non-returnable items
Damaged, defective, or incorrect items
How to start a return
Return shipping and original shipping charges
Refund timing
Exchanges
Order changes and cancellations
```

Link every support action to `/contact`. State no restocking fee for an eligible return, a 48-hour damage-report window, customer-paid preference returns, 3–5 business-day internal refund processing, and possible additional financial-institution posting time.

- [ ] **Step 2: Implement Shipping metadata and sections**

Add `Metadata` with title “Shipping Policy | AquaCraft”.

Render one Standard Shipping row only:

```text
Cost: Free over $75; otherwise $7.99
Estimated transit: 2–5 business days after shipment
Order processing: 1–2 business days
```

Add sections for processing, estimates, tracking/split shipments, address changes, delays/backorders, delivered/lost/damaged packages, returned-to-sender packages, and U.S.-only scope.

- [ ] **Step 3: Run the policy test**

Run:

```powershell
npm run test:policies
```

Expected: still FAIL only for remaining legacy Terms, Privacy, FAQ, Contact, and missing policy links.

### Task 4: Rewrite Privacy and add Browser Storage disclosure

**Files:**
- Modify: `src/app/policies/privacy/page.tsx`
- Create: `src/app/policies/cookies/page.tsx`

- [ ] **Step 1: Implement Privacy metadata and current-state notice**

State clearly:

```text
AquaCraft is currently a static storefront preview.
The site does not currently submit checkout, contact, or newsletter information to a production backend.
Non-essential analytics and advertising trackers are not currently installed.
```

- [ ] **Step 2: Implement complete Privacy sections**

Cover information categories, sources, purposes, disclosures, retention, security, U.S. state rights, request verification, authorized agents, appeals, non-discrimination, universal opt-out signals, children, third-party links, changes, and contact.

Use conditional legal wording such as “where applicable” and do not claim universal statutory coverage. State that data is not currently sold or shared for cross-context behavioral advertising.

- [ ] **Step 3: Implement Browser Storage & Cookies**

List:

```text
aquacraft-cart — saved cart contents
aquacraft-auth — local demo account/session state
aquacraft-wishlist — saved favorites
```

Explain that these are local-storage entries, how clearing browser site data removes them, and that adding analytics or advertising tools requires updated disclosure and consent handling.

- [ ] **Step 4: Run TypeScript validation**

Run:

```powershell
npx tsc --noEmit
```

Expected: PASS.

### Task 5: Rewrite Terms and add Accessibility statement

**Files:**
- Modify: `src/app/policies/terms/page.tsx`
- Create: `src/app/policies/accessibility/page.tsx`

- [ ] **Step 1: Implement complete AquaCraft Terms**

Add metadata and sections for acceptance, eligibility, accounts, products and display, pricing/availability, orders, payment/taxes, shipping/returns, acceptable use, IP, third-party services, disclaimers, liability, indemnity, governing Colorado law, severability/waiver, changes, and contact.

Include:

```text
An order acknowledgement is not acceptance.
AquaCraft may reject or cancel an order and will refund captured payment.
Mandatory consumer protections are not excluded.
No delivery date is guaranteed.
```

- [ ] **Step 2: Implement Accessibility statement**

Add metadata, a WCAG 2.2 Level AA target, ongoing improvement language, accessibility measures, third-party limitation language, and a `/contact` feedback route. Do not claim complete conformance.

- [ ] **Step 3: Scan for old-brand references**

Run:

```powershell
rg -n "ModelForge|modelforge" src
```

Expected: no matches.

### Task 6: Synchronize Footer, FAQ, Contact, and deployment checklist

**Files:**
- Modify: `src/components/layout/Footer.tsx`
- Modify: `src/app/faq/page.tsx`
- Modify: `src/app/contact/page.tsx`
- Create: `docs/deployment-policy-checklist.md`

- [ ] **Step 1: Add policy links**

Add:

```ts
{ href: "/policies/cookies", label: "Cookies & Storage" },
{ href: "/policies/accessibility", label: "Accessibility" },
```

- [ ] **Step 2: Align FAQ promises**

Replace direct email references with `/contact`-oriented wording. Clarify:

```text
Cancellation requests must be made within one hour and are not guaranteed after fulfillment begins.
Transit is estimated at 2–5 business days after 1–2 business days of processing.
Return requests start within seven calendar days.
Customer-paid return shipping applies unless damage, defect, or fulfillment error is verified.
```

- [ ] **Step 3: Write the deployment policy checklist**

Replace the Contact page’s demo email and phone cards with truthful support guidance and the confirmed “Colorado, USA” location. Change the form confirmation so it does not falsely claim that the static form transmitted a message; instead, explain that support submission will be available when the store launches.

- [ ] **Step 4: Write the deployment policy checklist**

Require legal entity/DBA, mailing address, monitored support/privacy channels, real Contact details, connected contact form, final geographic coverage, payment provider verification, live data-provider inventory, consent controls, and legal review before production.

- [ ] **Step 5: Run content and lint checks**

Run:

```powershell
npm run test:policies
npm run lint
```

Expected: both PASS.

### Task 7: Production verification

**Files:**
- Verify all modified and created files.

- [ ] **Step 1: Build the production site**

Run:

```powershell
npm run build
```

Expected: build succeeds and statically generates the six policy routes.

- [ ] **Step 2: Verify route and copy integrity**

Run:

```powershell
rg -n "ModelForge|modelforge|support@aquacraft\.com|privacy@aquacraft\.com|Express|Overnight|30-day|30 day" src/app/policies src/app/faq/page.tsx src/components/layout/Footer.tsx
```

Expected: no matches.

- [ ] **Step 3: Review the deployment gate**

Confirm `docs/deployment-policy-checklist.md` contains every unresolved launch fact and that none of those facts are invented in public policy copy.
