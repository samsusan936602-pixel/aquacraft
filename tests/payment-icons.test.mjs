import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import test from "node:test";

const projectRoot = new URL("../", import.meta.url);

test("payment marks use the six supported local SVG assets", async () => {
  const component = await readFile(
    new URL("src/components/ui/PaymentIcons.tsx", projectRoot),
    "utf8",
  );
  const supported = [
    "visa",
    "mastercard",
    "amex",
    "paypal",
    "apple-pay",
    "google-pay",
  ];

  for (const method of supported) {
    const assetPath = `/images/payments/${method}.svg`;
    assert.match(component, new RegExp(assetPath.replaceAll("/", "\\/")));

    const svg = await readFile(
      new URL(`public${assetPath}`, projectRoot),
      "utf8",
    );
    assert.match(svg, /^<svg\b/);
  }

  assert.doesNotMatch(component, /Discover|ShopPay|discover|shop-pay/);
});

test("payment copy does not advertise unsupported methods", async () => {
  const terms = await readFile(
    new URL("src/app/policies/terms/page.tsx", projectRoot),
    "utf8",
  );

  assert.doesNotMatch(terms, /Discover|Shop Pay/);
});
