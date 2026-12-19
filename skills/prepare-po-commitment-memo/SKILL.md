---
name: prepare-po-commitment-memo
description: "Summarize outstanding approved purchase commitments for the accounts payable team before invoices arrive."
triggers:
  - "prepare a purchase commitment memo"
  - "অনুমোদিত ক্রয়াদেশের অবশিষ্ট অঙ্গীকার দেখান"
---

# prepare po commitment memo

Use the supplied cutoff, approved PO versions, cancellations, invoices and coding references. Match by entity, vendor, PO line, unit and currency. Keep only the latest effective approved terms. Flag missing or conflicting revisions. A draft or unapproved increase stays outside the approved total. For each line show the net approved amount after authorized cancellations, the amount covered by distinct matched bills, and the remaining unbilled commitment. Track receipts separately: a receipt alone does not reduce the unbilled amount. Split received-unbilled from undelivered only where matched quantities and prices support the split. Flag overbilling rather than hiding a negative balance.

Return an internal memo keyed by PO version and line, with expected delivery date, calculation, source IDs, currency and supplied account, class or project. Identify missing coding explicitly. Show unknown charges separately and subtotal only comparable amounts. This is a purchasing record for a future invoice match. Do not book an expense, create a bill or send an order.

Adapted for BanglaClaw from [Anthropic's restock instructions](https://github.com/anthropics/knowledge-work-plugins/blob/0f9465302d18cc503f46846404d270678dc2e971/small-business/skills/restock/SKILL.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
