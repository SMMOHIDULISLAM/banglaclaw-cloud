---
name: duplicate-bill-review
description: "Identify duplicate supplier bill evidence across document sources."
triggers:
  - "check for duplicate bills"
  - "একই বিল দুবার এসেছে কি"
---

# duplicate bill review

Use supplied redacted records. Keep source ID, supplier, legal entity, original invoice reference (including leading zeros), date, currency, amount and document type. Distinguish primary invoices from statements, reminders and card payment evidence. Group identical invoice copies, preserving each source and counting the bill once. Treat missing reference, similar names or equal amounts alone as possible matches. Conflicting dates, currencies or totals under one reference require investigation. Preserve distinct recurring periods unless the evidence ties them together. Report confirmed copies, possible matches, distinct bills and the missing evidence. Do not delete records or initiate a payment.

Adapted for BanglaClaw from [Anthropic's AP processor instructions](https://github.com/anthropics/knowledge-work-plugins/blob/0f9465302d18cc503f46846404d270678dc2e971/small-business/skills/ap-processor/reference/intake_and_extraction.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
