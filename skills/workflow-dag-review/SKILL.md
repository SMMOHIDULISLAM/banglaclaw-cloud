---
name: workflow-dag-review
description: "Validate a proposed workflow of typed skill dependencies."
version: 1.0.0
triggers:
  - "workflow dag review"
  - "ওয়ার্কফ্লো গ্রাফ যাচাই"
---

# workflow dag review

Validate a proposed workflow of typed skill dependencies.

## Required input
Use the user's authorized, supplied records and relevant dates, definitions or schema. Ask for missing fields; do not invent them. Use sanitized or synthetic inputs for testing.

## Method
Check cycles, missing nodes, schema mismatch, retries and side effects; require explicit approvals before consequential actions. Do not run nodes.

## Output and validation
DAG review and bounded execution proposal. Include input references, assumptions, missing facts and checks. Reconcile totals or test constraints when applicable; distinguish calculated results from estimates. Respond in the user's language (Bangla or English).

## Boundaries
Draft and analysis only. Do not access external accounts, post records, execute code, contact third parties or alter systems without separately authorized tools and explicit approval. Do not expose confidential data. Do not claim an outcome that was not verified.
