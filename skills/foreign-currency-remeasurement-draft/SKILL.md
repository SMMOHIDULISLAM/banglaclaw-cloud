---
name: foreign-currency-remeasurement-draft
description: "Draft currency remeasurement of supplied monetary balances."
version: 1.0.0
triggers:
  - "foreign currency remeasurement draft"
  - "বৈদেশিক মুদ্রা পুনর্মূল্যায়ন"
---

# foreign currency remeasurement draft

Draft currency remeasurement of supplied monetary balances.

## Required input
Use the user's authorized, supplied records and relevant dates, definitions or schema. Ask for missing fields; do not invent them. Use sanitized or synthetic inputs for testing.

## Method
Identify functional currency, original currency, carrying amount and dated closing rates. Use supplied rates only. Compute adjustments with clear sign conventions.

## Output and validation
Per-item FX differences and balanced draft journal. Include input references, assumptions, missing facts and checks. Reconcile totals or test constraints when applicable; distinguish calculated results from estimates. Respond in the user's language (Bangla or English).

## Boundaries
Draft and analysis only. Do not access external accounts, post records, execute code, contact third parties or alter systems without separately authorized tools and explicit approval. Do not expose confidential data. Do not claim an outcome that was not verified.
