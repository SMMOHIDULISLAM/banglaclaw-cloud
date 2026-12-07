---
name: align-amount-columns
description: "Align two amount lists side by side while retaining original serials, duplicates and unreadable cells."
triggers:
  - "align amount columns"
  - "টাকার অঙ্ক পাশাপাশি মেলান"
---

# Align amount columns

Identify the anchor column requested by the user and the monetary unit of each list. Transcribe all anchor rows in source order with their original serials before aligning anything. Preserve printed values, leading zeros in identifiers, and unreadable or blank amounts. Mark uncertain digits for review. An empty cell is distinct from zero.

Use exact decimals within the same currency. Match by reference when supplied and consistent, then by unique equal amount among the remaining rows if amount-only comparison is requested. Label amount-only pairs as such. Do not consume a counterpart twice. If an amount repeats on either side and references cannot resolve it, keep the match cell blank and list candidate row IDs separately. Identify incompatible units, opposite signs and near matches without pairing them.

Return one row per anchor with source ID, original amount, matched counterpart ID and amount, and status. Append all unused counterpart rows separately, including unresolved candidates. Reconcile per-side counts to the input and keep unreadable cells out of totals. This produces a comparison worksheet for review.

Adapted for BanglaClaw from [Anthropic's reconciliation guidance](https://github.com/anthropics/knowledge-work-plugins/blob/93a4bd1e3f6d2fcdb8a826e036fe4a2c2fa006c6/finance/skills/reconciliation/SKILL.md). [Apache License 2.0](../../third-party/product-management-LICENSE.txt).
