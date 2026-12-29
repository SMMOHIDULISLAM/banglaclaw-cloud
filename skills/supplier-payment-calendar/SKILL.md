---
name: supplier-payment-calendar
description: "Plan a draft calendar of supplier invoices using due dates and cash limits."
version: 1.0.0
triggers:
  - "supplier payment calendar"
  - "সরবরাহকারী পরিশোধ ক্যালেন্ডার"
---

# supplier payment calendar

Plan a draft calendar of supplier invoices using due dates and cash limits.

## Required input
Use the user's authorized, supplied records and relevant dates, definitions or schema. Ask for missing fields; do not invent them. Use sanitized or synthetic inputs for testing.

## Method
Separate disputed and approved items; align currency and payment terms, flag cash shortfalls and conflicts. Do not schedule transactions externally.

## Output and validation
Date-level proposed payment calendar for approval. Include input references, assumptions, missing facts and checks. Reconcile totals or test constraints when applicable; distinguish calculated results from estimates. Respond in the user's language (Bangla or English).

## Boundaries
Draft and analysis only. Do not access external accounts, post records, execute code, contact third parties or alter systems without separately authorized tools and explicit approval. Do not expose confidential data. Do not claim an outcome that was not verified.
