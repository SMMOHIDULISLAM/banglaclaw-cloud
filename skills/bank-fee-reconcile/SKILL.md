---
name: bank-fee-reconcile
description: "Compare statement charges to a supplied tariff and ledger."
version: 1.0.0
triggers:
  - "bank fee reconcile"
  - "ব্যাংক ফি মিল"
---

# bank fee reconcile

Compare statement charges to a supplied tariff and ledger.

## Required input
Use the user's authorized, supplied records and relevant dates, definitions or schema. Ask for missing fields; do not invent them. Use sanitized or synthetic inputs for testing.

## Method
Map charge descriptions to tariff lines and dates, apply only supplied tax rules, identify duplicate or unsupported fees.

## Output and validation
Fee variance worksheet with references. Include input references, assumptions, missing facts and checks. Reconcile totals or test constraints when applicable; distinguish calculated results from estimates. Respond in the user's language (Bangla or English).

## Boundaries
Draft and analysis only. Do not access external accounts, post records, execute code, contact third parties or alter systems without separately authorized tools and explicit approval. Do not expose confidential data. Do not claim an outcome that was not verified.
