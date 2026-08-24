# AquaCraft Deployment Policy Checklist

Complete every item below before the production storefront accepts orders, messages, newsletter subscriptions, or account registrations. Policy copy is operational content, not a substitute for advice from qualified legal counsel.

## Business identity and contact

- [ ] Confirm the legal entity name registered in Colorado.
- [ ] Confirm whether “AquaCraft” is the legal name or a DBA/trade name and display the relationship where required.
- [ ] Add the complete business mailing address.
- [ ] Add a monitored customer-support email or support portal.
- [ ] Add a monitored privacy-rights email or request portal.
- [ ] Add an accessibility feedback channel.
- [ ] Add a real customer-service phone number only if the business will monitor it.
- [ ] Remove every preview-status notice after the corresponding live service is connected and tested.

## Forms and communications

- [ ] Connect the Contact form to a production inbox or ticketing system.
- [ ] Add server-side validation, abuse protection, a success receipt, and a tested failure message.
- [ ] Connect newsletter signup to the selected email provider.
- [ ] Record and honor marketing consent, unsubscribe, and suppression requirements.
- [ ] Update Privacy and Browser Storage disclosures with the support and email providers.

## Checkout and payments

- [ ] Confirm the live payment processor and its legal entity/display requirements.
- [ ] Confirm which of Visa, Mastercard, American Express, PayPal, Apple Pay, and Google Pay are actually available.
- [ ] Remove any payment mark that is not available at live checkout.
- [ ] Confirm tax calculation, billing descriptors, payment authorization, refund flow, and fraud-screening behavior.
- [ ] Update Privacy with the payment, fraud, tax, and checkout providers and their data roles.

## Shipping operations

- [ ] Confirm the Colorado fulfillment origin.
- [ ] Confirm the 1–2 business-day processing target with the fulfillment workflow.
- [ ] Confirm the 2–5 business-day Standard Shipping estimate with the selected carrier service.
- [ ] Confirm free Standard Shipping over $75 and the $7.99 rate below $75.
- [ ] Confirm shipping eligibility for Alaska, Hawaii, U.S. territories, PO boxes, APO/FPO addresses, and U.S. minor outlying islands.
- [ ] Configure checkout to reject unsupported destinations before payment.
- [ ] Define the internal process for delays, backorders, lost packages, damage claims, split shipments, and returned-to-sender packages.
- [ ] Test tracking notifications and make sure the sender contact is monitored.

## Returns and refunds

- [ ] Train support to apply the 7-calendar-day return-request window consistently.
- [ ] Confirm the 48-hour reporting process for visible damage, defects, missing contents, and incorrect items.
- [ ] Confirm the no-restocking-fee promise for eligible returns.
- [ ] Configure prepaid return shipping for verified damage, defects, and fulfillment errors.
- [ ] Confirm that preference-based return shipping is customer-paid.
- [ ] Test refunds to the original payment method and the 3–5 business-day internal processing target.
- [ ] Confirm how non-returnable, final-sale, customized, and gift-card items will be identified before purchase.

## Privacy, storage, and security

- [ ] Inventory every production data flow: hosting logs, checkout, payments, fraud, tax, shipping, support, email, accounts, analytics, advertising, reviews, chat, and social embeds.
- [ ] Record the categories, purposes, recipients, retention periods, and deletion procedures for each data flow.
- [ ] Update the Privacy Policy and Browser Storage & Cookies page with the actual provider stack.
- [ ] Implement cookie consent or opt-out controls where required by the deployed technology and target markets.
- [ ] Test Global Privacy Control and other legally required universal opt-out mechanisms if targeted advertising, sale, or qualifying sharing is introduced.
- [ ] Establish identity verification, authorized-agent, appeal, and response workflows for applicable state privacy requests.
- [ ] Establish reasonable security controls, incident response, access limits, data minimization, and secure disposal.
- [ ] Do not collect full payment-card credentials in AquaCraft forms or logs.

## Accessibility and quality

- [ ] Test the complete live purchase path using keyboard-only navigation.
- [ ] Test labels, focus order, error messages, zoom/reflow, contrast, and meaningful image alternatives.
- [ ] Review third-party checkout, reviews, chat, and embedded tools for accessibility.
- [ ] Document known limitations and practical alternatives.
- [ ] Route accessibility reports to a monitored owner with a response workflow.

## Legal and launch approval

- [ ] Have qualified counsel review the Returns & Refunds Policy, Shipping Policy, Privacy Policy, Browser Storage & Cookies page, Terms of Service, and Accessibility statement.
- [ ] Confirm whether additional state notices, warranty language, product warnings, arbitration terms, SMS terms, or international disclosures are actually required.
- [ ] Record the final legal approval date and update every policy’s “Last updated” date when launch changes are published.
- [ ] Re-run `npm run test:policies`, `npm run lint`, and `npm run build` after all deployment substitutions.
