---
name: review-query-fanout
description: "Review supplied application code for repeated data fetches inside loops and estimate query counts."
triggers:
  - "check this loop for repeated queries"
  - "লুপে কতবার কুয়েরি চলে দেখুন"
---

# Review repeated queries in a loop

Trace the supplied read path from the initial fetch through each loop and lazy-loaded relationship. Distinguish actual backend calls from constructing a query or reading an already-loaded object. State assumptions about cache lifetime, batch size and repeated IDs. Count fixed and per-item calls separately. Give a formula for an empty result, repeated keys and distinct keys, and label every calculated count as an estimate unless an actual trace is supplied.

Identify the smallest batch lookup, prefetch or request-scoped cache that would remove repeated work. Preserve output order, duplicates, missing-key behavior, pagination and existing tenant filters. Consider the batch limit and any join that would multiply rows. Compare the estimated before and after counts on a small synthetic input. Give a local instrumentation check that could verify the estimate. Keep database access offline.

Adapted for BanglaClaw from [Anthropic's code review instructions](https://github.com/anthropics/knowledge-work-plugins/blob/0f9465302d18cc503f46846404d270678dc2e971/engineering/skills/code-review/SKILL.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
