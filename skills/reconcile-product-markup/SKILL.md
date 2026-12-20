---
name: reconcile-product-markup
description: "Compare supplied product page facts with its structured Product and Offer data for the same variant."
triggers:
  - "compare product schema to visible facts"
  - "পণ্যের স্কিমার সঙ্গে পৃষ্ঠার তথ্য মিলান"
---

# reconcile product markup

Use the supplied visible page snapshot and JSON-LD from the same date, locale and selected variant. Inspect Product nodes, offer references and nested or graph-based records. Resolve IDs within the supplied document. Match by the variant identifier or another evidenced relationship; a parent range or sibling offer does not establish the selected variant price.

For each comparable field list the visible value, structured value, source locator and finding. Check price and currency together, stock status, SKU, pack size and displayed review counts. Normalize harmless formatting differences. Flag contradictory duplicate nodes, ambiguous scope and unsupported ratings separately. Suggest the smallest correction supported by visible facts. If the reference record is incomplete, request the missing excerpt. Return an offline review without claiming rich-result eligibility or deployed changes.

Adapted for BanglaClaw from [Anthropic's SEO and AI visibility guidance](https://github.com/anthropics/knowledge-work-plugins/blob/0f9465302d18cc503f46846404d270678dc2e971/small-business/skills/seo-ai-visibility/reference/ai_visibility.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
