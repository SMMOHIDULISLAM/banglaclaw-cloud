---
name: accrual-reversal-check
description: "Match prior-period accruals to their posted or proposed reversals."
version: 1.0.0
triggers:
  - "accrual reversal check"
  - "অ্যাক্রুয়াল রিভার্সাল মিল"
---

# accrual reversal check

## Required inputs
Accrual journal IDs, accounts, prior period amounts, reversal dates and journal lines.

## Method
Match by reference and account; flag missing, duplicated, partial or late reversals; distinguish actual evidence from proposed journals.

## Output
Reversal status worksheet and adjustment draft if requested.

## Validation
Reconcile debit and credit totals, periods and currencies.

## Boundaries
Use only authorized data. Ask for missing inputs. Draft-only; no external side effects, credential access, account changes, or claims of execution. Respond in Bangla or English as requested.
