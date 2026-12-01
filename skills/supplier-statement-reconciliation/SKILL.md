---
name: supplier-statement-reconciliation
description: "Find differences between a vendor statement and the payable ledger."
triggers:
  - "reconcile supplier statement"
  - "সরবরাহকারীর স্টেটমেন্ট মিলান"
---

# supplier statement reconciliation

Align the supplier, legal entity, currency and closing date. Compare open items by document ID, type and signed balance. Keep invoices, payments and credits distinct. Tie opening balance plus movements to closing when available. List statement-only, ledger-only and amount differences; show statement minus ledger and explain its components with signed amounts. Do not presume that an unmatched invoice is unpaid, a ledger-only item is settled or an unapplied credit belongs to a particular invoice. Request the minimum supporting document for each unresolved difference. Produce a reconciliation draft only.

Adapted for BanglaClaw from [Anthropic's AP processor instructions](https://github.com/anthropics/knowledge-work-plugins/blob/0f9465302d18cc503f46846404d270678dc2e971/small-business/skills/ap-processor/reference/matching_and_exceptions.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
