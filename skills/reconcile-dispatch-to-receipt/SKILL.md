---
name: reconcile-dispatch-to-receipt
description: "Reconcile supplier dispatch lines to physical counts at the receiving dock before invoicing."
triggers:
  - "compare dispatch and dock counts"
  - "চালানের সঙ্গে গুদামের গণনা মেলান"
---

# reconcile dispatch to receipt

Use the supplied dispatch note, receiving records, evidence of completeness, and cutoff. Match each shipment, destination, line, item and lot where applicable. Combine split receipts only when their links are unambiguous. Keep units as recorded and convert with a documented item-specific pack factor. Flag unmatched receipts, conflicting event IDs and missing conversions. Count repeat copies of the same event once.

Compare dispatched quantity with physical arrivals through the cutoff. If the receipt gives an inclusive total, use it once; otherwise sum mutually exclusive condition counts such as accepted, damaged and held. Keep subsequent returns separate. Report dispatched minus arrived as a signed quantity per comparable line. A positive balance is outstanding at cutoff. Call it a confirmed shortage only when receiving is complete and the evidence supports it. Without a count or evidence of zero arrivals, mark the balance unknown. List pending deliveries separately and never offset different items.

Return shipment line, unit, dispatch count, physical count, condition breakdown, difference, status, evidence IDs and next check. Work offline without posting inventory adjustments.

Fixture: dispatch D1 lists 3 cartons of item A at 8 pieces each. Receipt R1 lists 17 accepted and 2 damaged; a second copy repeats R1. R2 lists 3 held. At cutoff, 22 arrived and 2 remain outstanding. A return of one accepted piece the next day leaves the historical dock count at 22.

Adapted for BanglaClaw from [Anthropic’s reconciliation workflow](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/finance/skills/reconciliation/SKILL.md). [Apache License 2.0](../../third-party/product-management-LICENSE.txt).
