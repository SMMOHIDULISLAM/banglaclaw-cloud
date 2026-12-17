---
name: schedule-book-depreciation
description: "Calculate book depreciation for tangible assets and reconcile each period charge to the asset register."
triggers:
  - "prepare a book depreciation schedule"
  - "স্থায়ী সম্পদের অবচয় হিসাব করুন"
---

# schedule book depreciation

Use the supplied asset register, period, accounting policy and ledger. Record asset ID, depreciable cost, residual value, opening accumulated depreciation, in-service date, useful life, method and any disposal. Apply the stated start, disposal and partial-period conventions. Hold assets with missing material inputs or inconsistent carrying amounts for review.

For straight line divide cost less residual by the useful life in matching periods. For units of production apply the documented depreciable cost per lifetime unit to actual units. Cap the charge at the remaining depreciable amount. Show the calculation by asset and currency, the period charge, accumulated depreciation and closing carrying value for assets retained. Show disposals separately using supplied facts. Compare the expected charge to what was already booked for the same period and asset. Draft only the supported difference with equal debit and credit, specifying the direction for overbookings. No ledger posting.

Adapted for BanglaClaw from [Anthropic's journal entry preparation guide](https://github.com/anthropics/knowledge-work-plugins/blob/0f9465302d18cc503f46846404d270678dc2e971/finance/skills/journal-entry-prep/SKILL.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
