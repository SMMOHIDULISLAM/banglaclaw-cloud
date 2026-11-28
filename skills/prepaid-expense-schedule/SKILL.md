---
name: prepaid-expense-schedule
description: "Build a reviewable schedule for releasing prepaid costs into expense."
triggers:
  - "prepare a prepaid expense schedule"
  - "অগ্রিম ব্যয়ের তফসিল"
---

# Prepaid expense schedule

Work from the supplied coverage dates, original amount, currency, amortization basis and prior postings. Identify the period under review. Preserve the distinction between payment date and the first period of benefit. Use equal monthly installments only when supported by the supplied terms. For a partial month, missing basis or conflicting amounts, show the gap instead of guessing.

Show the opening prepaid balance, additions, supported period expense and closing balance for each period. Round to the currency precision and allocate any rounding residual to the final covered installment so the total equals the supported cost. Reconcile cumulative expense with amounts already posted for the same coverage and period. Show only the remaining adjustment as a draft debit and credit, with document references and any missing account codes. If actual postings are unknown, label the proposed adjustment pending. Never post to a ledger.

Adapted for BanglaClaw from [Anthropic's journal entry instructions](https://github.com/anthropics/knowledge-work-plugins/blob/5e504ae11498f2b8daa30d86b7dab97b2ecd8092/finance/skills/journal-entry/SKILL.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
