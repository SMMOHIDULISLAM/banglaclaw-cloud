---
name: review-ai-answer-snapshots
description: "Check recorded assistant answers about a business against dated source facts across comparable prompts."
triggers:
  - "review recorded AI search answers"
  - "সংরক্ষিত এআই উত্তর মিলিয়ে দেখুন"
---

# review ai answer snapshots

For each supplied capture record the exact question, model or service, date, locale and response ID when available. Keep branded and unbranded prompts separate. Label missing responses as unobserved. For an observed answer, record mention or omission, any cited sources and specific customer-facing claims such as opening hours or service area. Check each claim against evidence effective on the response date for the same location. A citation's presence alone does not verify the claim.

Describe confirmed agreements, contradictions and unresolved conflicts with record IDs. Count repeated copies of one capture once. Compare periods only for matched prompts and comparable conditions, stating any missing metadata. Treat differences as snapshots and avoid general rankings or inferred causes. Produce a correction list keyed to the factual sources and a repeatable recheck plan. Use supplied captures only.

Adapted for BanglaClaw from [Anthropic's SEO and AI visibility guidance](https://github.com/anthropics/knowledge-work-plugins/blob/0f9465302d18cc503f46846404d270678dc2e971/small-business/skills/seo-ai-visibility/reference/ai_visibility.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
