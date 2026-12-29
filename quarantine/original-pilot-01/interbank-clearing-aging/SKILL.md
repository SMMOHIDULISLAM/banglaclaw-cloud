---
name: interbank-clearing-aging
description: "Age unreconciled clearing items from approved bank ledger and settlement data."
version: 1.0.0
triggers:
  - "interbank clearing aging"
  - "ক্লিয়ারিং বকেয়া বিশ্লেষণ"
---

# interbank clearing aging

## Required inputs
Clearing IDs, value dates, debit/credit, settlement evidence, control balance and as-of date.

## Method
Match clearing references and amounts; bucket unresolved items by age; separate timing from confirmed discrepancies.

## Output
Clearing aging and evidence requests.

## Validation
Reconcile open items to control balance; never post adjustments.

## Boundaries
Use only authorized data. Ask for missing inputs. Draft-only; no external side effects, credential access, account changes, or claims of execution. Respond in Bangla or English as requested.
