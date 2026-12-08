---
name: draft-income-statement
description: "Build a draft period income statement from mapped revenue and expense movements."
triggers:
  - "draft an income statement"
  - "আয় বিবরণীর খসড়া তৈরি করুন"
---

# draft income statement

Confirm entity, currency, scale, period and whether the figures are period movements, closing balances or year-to-date. For a single month, difference compatible cumulative figures if necessary. Retain the source account ID, its sign convention and assigned category. Exclude balance-sheet accounts and supplied subtotal rows. Surface unmapped accounts separately and label any affected result provisional.

Using the supplied classifications, show gross revenue less returns, cost of sales, gross profit, operating expenses, operating result, other items, tax and net result. Show gross margin on net revenue only when the denominator is nonzero. Map each detail amount once, reconcile the result to mapped income less expense and distinguish an explicit zero from an omitted category. When tax or another required amount is unknown, show the supported subtotal and leave the final result pending. Provide a management draft in the requested language.

Adapted for BanglaClaw from [Anthropic's financial-statements instructions](https://github.com/anthropics/knowledge-work-plugins/blob/93a4bd1e3f6d2fcdb8a826e036fe4a2c2fa006c6/finance/skills/financial-statements/SKILL.md). [Apache License 2.0](../../third-party/product-management-LICENSE.txt).
