---
name: three-way-invoice-match
description: "Compare supplier invoice lines with purchase orders and accepted receipts."
triggers:
  - "match invoice to receipts"
  - "ক্রয়াদেশ ও রসিদের সঙ্গে বিল মিলান"
---

# three way invoice match

Work from supplied copies for one entity, supplier, SKU, PO line, currency and cutoff. Check the units and price basis. Sum distinct accepted receipts net of returns. Deduct quantities already matched to prior invoices once from both ordered and received balances. Identify duplicates before allocating. If records are missing or conversions uncertain, mark the line unresolved; missing evidence is not a zero receipt.

Compare the current invoice quantity with the smaller remaining ordered and received quantity, floored at zero. Report separately the supported units at PO price, excess units at invoice price, and price variance on supported units only. These components reconcile to the billed goods subtotal without double counting. Show freight, tax and credits separately. Cite document IDs and use only supplied tolerance policy. A discrepancy requires investigation; it does not establish fraud. Return a review table, without posting or paying.

Adapted for BanglaClaw from [Anthropic's AP processor instructions](https://github.com/anthropics/knowledge-work-plugins/blob/0f9465302d18cc503f46846404d270678dc2e971/small-business/skills/ap-processor/reference/matching_and_exceptions.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
