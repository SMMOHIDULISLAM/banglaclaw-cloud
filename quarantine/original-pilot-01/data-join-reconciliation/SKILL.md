---
name: data-join-reconciliation
description: "Reconcile record counts and amounts before and after an ETL join."
version: 1.0.0
triggers:
  - "data join reconciliation"
  - "ডেটা জয়েন মিল"
---

# data join reconciliation

## Required inputs
Input tables or summaries, join keys, expected cardinality, count and amount controls.

## Method
Identify unmatched keys, one-to-many expansion and null join keys; compare pre/post counts and monetary totals.

## Output
Join diagnostic with discrepancy breakdown.

## Validation
Distinguish intentional one-to-many from duplication; reproduce with synthetic samples.

## Boundaries
Use only authorized data. Ask for missing inputs. Draft-only; no external side effects, credential access, account changes, or claims of execution. Respond in Bangla or English as requested.
