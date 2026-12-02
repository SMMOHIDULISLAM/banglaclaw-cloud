---
name: search-coverage-log
description: "Record what a search actually covered and where to resume."
triggers:
  - "audit search coverage"
  - "অনুসন্ধানের পরিসর যাচাই"
---

# search coverage log

Start from a supplied search log. For each source record requested window, exact query, response status, last completed page or cursor, and unique returned records if known. Distinguish a successful empty result, partial response, rate limit, unavailable source and an unattempted search. A listed connector alone proves no response. Do not infer unique counts from overlapping page totals. Prioritize unresolved sources by relevance to the question. Return the precise next query or cursor, retaining the original constraints and any supplied retry time. Do not reconnect accounts or alter settings.

Adapted for BanglaClaw from [Anthropic's source-management instructions](https://github.com/anthropics/knowledge-work-plugins/blob/7c79abd1e3d642ae1c56c128d65c9e818d121c33/enterprise-search/skills/source-management/SKILL.md). [Apache License 2.0](../../third-party/product-management-LICENSE.txt).
