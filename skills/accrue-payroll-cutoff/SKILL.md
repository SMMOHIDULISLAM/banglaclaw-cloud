---
name: accrue-payroll-cutoff
description: "Calculate aggregate payroll earned by the cutoff for a pay cycle spanning reporting periods."
triggers:
  - "calculate the payroll cutoff accrual"
  - "মাস শেষে বেতনের বকেয়া হিসাব করুন"
---

# accrue payroll cutoff

Use anonymous department totals, pay-cycle dates, the supplied working calendar and the stated pay basis. For evenly earned fixed payroll, multiply the eligible cycle amount by working days earned through cutoff divided by total working days in the cycle. For hourly pay use actual eligible hours and rates. Separate employee earnings from employer costs and apply only explicitly supplied rates to their stated bases. Keep unknown rates or missing hours open.

Compare each earned component with amounts already recognized for the same service period, including outstanding accruals. Explain estimates or apparent excess postings. For supported adjustments show period, currency, department, source IDs, expense debit and matching liability credit. List any policy-based reversal date and the evidence needed to reconcile against the final payroll. Exclude personal identifiers and return an internal draft.

Adapted for BanglaClaw from [Anthropic's journal entry preparation guide](https://github.com/anthropics/knowledge-work-plugins/blob/0f9465302d18cc503f46846404d270678dc2e971/finance/skills/journal-entry-prep/SKILL.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
