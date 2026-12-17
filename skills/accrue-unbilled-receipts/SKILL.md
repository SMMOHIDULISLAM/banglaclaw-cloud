---
name: accrue-unbilled-receipts
description: "Prepare a period-end accrual for accepted goods or services from receipts, invoices and existing journal lines."
triggers:
  - "calculate the unbilled receipt accrual"
  - "বিল না পাওয়া সরবরাহের দায় হিসাব করুন"
---

# accrue unbilled receipts

Match receipt, order line, supplier reference, currency and service period from the supplied records. Use quantities accepted by the cutoff and the documented price basis. Exclude unreceived orders and returned units. Deduplicate invoice and receipt references. Reconcile the value earned by the cutoff to amounts already recognized for that work, including booked invoices and outstanding accruals. Check postings and reversals as of the cutoff. A later invoice may support the estimate; its issue date alone cannot establish when it was booked.

Show accepted value, amount already recognized and remaining adjustment by line. Investigate an excess or conflicting match before proposing a release. For supported amounts draft a debit to the supplied expense, inventory or asset account and an equal credit to accrued liabilities. Mark unsupported coding or tax basis for review. Reference the period, currency, source IDs, and reversal treatment under the supplied policy. Keep all entries in draft.

Adapted for BanglaClaw from [Anthropic's journal entry preparation guide](https://github.com/anthropics/knowledge-work-plugins/blob/0f9465302d18cc503f46846404d270678dc2e971/finance/skills/journal-entry-prep/SKILL.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
