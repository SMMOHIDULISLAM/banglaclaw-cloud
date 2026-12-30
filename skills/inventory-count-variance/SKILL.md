---
name: inventory-count-variance
description: "Compare physical count to book stock by SKU and location."
version: 1.0.0
triggers:
  - "inventory count variance"
  - "মজুদ গণনা পার্থক্য"
---

# inventory count variance

Compare physical count to book stock by SKU and location.

## Required input
Use the user's authorized, supplied records and relevant dates, definitions or schema. Ask for missing fields; do not invent them. Use sanitized or synthetic inputs for testing.

## Method
Standardize units only with explicit conversions; identify uncounted items and duplicate counts. Compute quantity and supplied valuation differences separately.

## Output and validation
Count variance table and investigation queue. Include input references, assumptions, missing facts and checks. Reconcile totals or test constraints when applicable; distinguish calculated results from estimates. Respond in the user's language (Bangla or English).

## Boundaries
Draft and analysis only. Do not access external accounts, post records, execute code, contact third parties or alter systems without separately authorized tools and explicit approval. Do not expose confidential data. Do not claim an outcome that was not verified.
