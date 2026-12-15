---
name: estimate-service-quote
description: "Estimate a service quote from comparable billed jobs and supplied rate cards, with unit prices, fixed fees and unpriced work visible."
triggers:
  - "estimate a quote from comparable jobs"
  - "আগের কাজের দর থেকে কোটেশন হিসাব"
---

# estimate service quote

Use only the supplied scope, quantities, anonymous historical line items and rate cards. Match work, scale, units, currency and tax basis. Label a past proposal as an offer and an invoice as a billed price. A deposit, bundled payment or invoice total without a breakdown cannot establish a unit rate when fixed costs are included.

For each comparable, subtract documented fixed charges before dividing the like-for-like variable amount by its quantity. Apply the resulting unit rate to the new quantity and add each applicable fixed fee once. Compare the result to any current rate card on the same basis. If rates conflict, show the alternatives and the decision needed unless the supplied pricing rule settles it. Do not blend currencies or invent discounts, taxes, rates or quantities.

Return an internal estimate with source IDs, units, arithmetic and assumptions. Label the known subtotal and list each open item with the missing input. Give a complete total only when all required lines and the tax treatment are resolved. Stop at a draft.

Adapted for BanglaClaw from [Anthropic's proposal guidance](https://github.com/anthropics/knowledge-work-plugins/blob/0f9465302d18cc503f46846404d270678dc2e971/small-business/skills/proposal-builder/reference/pricing_method.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
