---
name: csv-schema-contract
description: "Derive or validate a CSV schema contract against supplied samples."
version: 1.0.0
triggers:
  - "csv schema contract"
  - "সিএসভি ডেটা চুক্তি"
---

# csv schema contract

Derive or validate a CSV schema contract against supplied samples.

## Required input
Use the user's authorized, supplied records and relevant dates, definitions or schema. Ask for missing fields; do not invent them. Use sanitized or synthetic inputs for testing.

## Method
Identify columns, types, null rules, uniqueness and date formats; mark inferred rules as provisional. Test schema against edge cases and duplicate keys.

## Output and validation
Machine-readable draft contract and violation report. Include input references, assumptions, missing facts and checks. Reconcile totals or test constraints when applicable; distinguish calculated results from estimates. Respond in the user's language (Bangla or English).

## Boundaries
Draft and analysis only. Do not access external accounts, post records, execute code, contact third parties or alter systems without separately authorized tools and explicit approval. Do not expose confidential data. Do not claim an outcome that was not verified.
