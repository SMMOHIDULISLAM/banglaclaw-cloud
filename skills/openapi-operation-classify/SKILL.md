---
name: openapi-operation-classify
description: "Classify operations in a supplied OpenAPI description by functionality and risk."
version: 1.0.0
triggers:
  - "openapi operation classify"
  - "API অপারেশন শ্রেণিবিন্যাস"
---

# openapi operation classify

Classify operations in a supplied OpenAPI description by functionality and risk.

## Required input
Use the user's authorized, supplied records and relevant dates, definitions or schema. Ask for missing fields; do not invent them. Use sanitized or synthetic inputs for testing.

## Method
Use operation IDs and explicit methods, schemas and auth definitions. Flag ambiguous side effects and unconstrained parameters; do not call endpoints.

## Output and validation
Candidate catalog with read/write risk and missing fields. Include input references, assumptions, missing facts and checks. Reconcile totals or test constraints when applicable; distinguish calculated results from estimates. Respond in the user's language (Bangla or English).

## Boundaries
Draft and analysis only. Do not access external accounts, post records, execute code, contact third parties or alter systems without separately authorized tools and explicit approval. Do not expose confidential data. Do not claim an outcome that was not verified.
