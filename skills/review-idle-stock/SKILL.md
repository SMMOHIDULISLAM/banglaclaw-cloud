---
name: review-idle-stock
description: "Identify inventory with evidenced zero sales and quantify its carrying cost by location and currency."
triggers:
  - "value stock with no sales"
  - "বিক্রি না হওয়া মজুতের মূল্য দেখান"
---

# review idle stock

Use a supplied sales window, stock availability history, ending quantities and unit costs. Group by SKU, variant and location. Separate gross sales from returns. Zero net sales can result from returns offsetting real sales. Identify confirmed idle stock only where the item was available throughout the stated window, coverage is complete and no gross units sold. Classify newly stocked items, stockout gaps and missing sales history as insufficient exposure. Show sales during partial exposure when known. Do not infer demand from unavailable days.

For each confirmed idle line multiply its owned ending units by the supported unit carrying cost. Exclude consignment held for others. Keep currencies separate and flag missing costs so a partial subtotal stays labeled. Rank comparable lines by carrying amount. Give the smallest evidence check needed before a disposition decision. The carrying amount measures inventory exposure; it does not establish recoverable cash, a write-down or a selling price. Produce a review list only.

Adapted for BanglaClaw from [Anthropic's restock instructions](https://github.com/anthropics/knowledge-work-plugins/blob/0f9465302d18cc503f46846404d270678dc2e971/small-business/skills/restock/SKILL.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
