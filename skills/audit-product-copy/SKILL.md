---
name: audit-product-copy
description: "Find listing copy gaps across a catalog export and draft product-specific fixes from confirmed attributes."
triggers:
  - "check catalog copy by variant"
  - "ক্যাটালগের পণ্যের বর্ণনা যাচাই করুন"
---

# audit product copy

Identify the catalog version, language, parent product, variant and image IDs. Count products, variants and images on their own denominators. Collapse duplicate export rows for the same entity; flag conflicting values. Find bare-SKU titles, identical descriptions that hide meaningful variant differences, missing search descriptions and image text that contradicts the supplied image evidence. Shared family text alone is acceptable when variant details are clear.

Prioritize affected products by comparable supplied sales figures for the same period. Unreported sales are unknown. Draft before-and-after fields for a small representative sample. Preserve model, units, size, quantity and compatibility exactly as documented. Describe an informative image only from supplied visual evidence. Flag missing evidence for review. Keep prices, stock, IDs and publishing state untouched. Return a review worksheet.

Adapted for BanglaClaw from [Anthropic's SEO and AI visibility guidance](https://github.com/anthropics/knowledge-work-plugins/blob/0f9465302d18cc503f46846404d270678dc2e971/small-business/skills/seo-ai-visibility/reference/catalog_refresh.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
