---
name: guarantee-expiry-register
description: "Build a guarantee expiry and documentary action register from supplied records."
version: 1.0.0
triggers:
  - "guarantee expiry register"
  - "গ্যারান্টি মেয়াদ তালিকা"
---

# guarantee expiry register

Build a guarantee expiry and documentary action register from supplied records.

## Required input
Use the user's authorized, supplied records and relevant dates, definitions or schema. Ask for missing fields; do not invent them. Use sanitized or synthetic inputs for testing.

## Method
Identify instrument ID, beneficiary, expiry, claim deadline and status; do not conflate expiry with release. Detect duplicate instruments and ambiguous extensions.

## Output and validation
Dated register with pending-document flags; no issuance or cancellation. Include input references, assumptions, missing facts and checks. Reconcile totals or test constraints when applicable; distinguish calculated results from estimates. Respond in the user's language (Bangla or English).

## Boundaries
Draft and analysis only. Do not access external accounts, post records, execute code, contact third parties or alter systems without separately authorized tools and explicit approval. Do not expose confidential data. Do not claim an outcome that was not verified.
