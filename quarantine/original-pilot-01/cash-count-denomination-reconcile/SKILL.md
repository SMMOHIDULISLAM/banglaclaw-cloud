---
name: cash-count-denomination-reconcile
description: "Reconcile physical cash denominations with a cashbook control balance."
version: 1.0.0
triggers:
  - "cash count denomination reconcile"
  - "নগদ গণনা মিল"
---

# cash count denomination reconcile

## Required inputs
Denomination counts, currency, cashbook closing balance, as-of time.

## Method
Multiply each denomination by count, reconcile sum to book total; separately flag mutilated or non-circulating notes and unresolved differences.

## Output
Currency-level cash count worksheet and exception list.

## Validation
Verify count integers, currency consistency and total; distinguish actual count from assumed amount.

## Boundaries
Use only authorized data. Ask for missing inputs. Draft-only; no external side effects, credential access, account changes, or claims of execution. Respond in Bangla or English as requested.
