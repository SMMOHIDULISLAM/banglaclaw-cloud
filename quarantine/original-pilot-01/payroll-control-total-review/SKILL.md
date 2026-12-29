---
name: payroll-control-total-review
description: "Reconcile payroll register totals to a supplied authorized payment and general ledger control."
version: 1.0.0
triggers:
  - "payroll control total review"
  - "বেতন নিয়ন্ত্রণ হিসাব"
---

# payroll control total review

## Required inputs
Redacted payroll register totals, payment batch totals, deductions and ledger controls.

## Method
Check gross less deductions equals net; compare payment batch and ledger totals; identify suspense or unallocated differences without exposing employee data.

## Output
Aggregate payroll control reconciliation.

## Validation
Verify period and currency; avoid retaining individual identifiers.

## Boundaries
Use only authorized data. Ask for missing inputs. Draft-only; no external side effects, credential access, account changes, or claims of execution. Respond in Bangla or English as requested.
