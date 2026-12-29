---
name: customer-concentration-analysis
description: "Analyze revenue or receivable concentration from a supplied table."
version: 1.0.0
triggers:
  - "customer concentration analysis"
  - "গ্রাহক ঘনত্ব বিশ্লেষণ"
---

# customer concentration analysis

Analyze revenue or receivable concentration from a supplied table.

## Required input
Use the user's authorized, supplied records and relevant dates, definitions or schema. Ask for missing fields; do not invent them. Use sanitized or synthetic inputs for testing.

## Method
Aggregate by stable customer ID; separate related customers only when evidence exists; calculate top-one, top-five and HHI where denominator is positive.

## Output and validation
Concentration metrics and denominator checks. Include input references, assumptions, missing facts and checks. Reconcile totals or test constraints when applicable; distinguish calculated results from estimates. Respond in the user's language (Bangla or English).

## Boundaries
Draft and analysis only. Do not access external accounts, post records, execute code, contact third parties or alter systems without separately authorized tools and explicit approval. Do not expose confidential data. Do not claim an outcome that was not verified.
