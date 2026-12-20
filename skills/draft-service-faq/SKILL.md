---
name: draft-service-faq
description: "Build a customer FAQ in Bangla or English from observed questions and approved service terms."
triggers:
  - "turn customer questions into a service FAQ"
  - "গ্রাহকের প্রশ্ন থেকে জিজ্ঞাসা পাতার খসড়া লিখুন"
---

# Draft a service FAQ

Use supplied anonymized questions and approved service facts with dates, locations and source IDs. Group genuine paraphrases under one customer question. Keep distinct questions when their answers depend on the branch, service tier or date. Leave unsupported topics in an internal list for confirmation.

Answer in the requested language, leading with the direct answer. Preserve the exact currency, minimum or starting price, unit, exception and eligibility condition. Retain a quoted form or service name where translation would change it. Resolve contradictory facts only if a supplied source explicitly supersedes the other for that period and location. Otherwise identify the precise conflict for the owner and withhold the disputed claim from the draft.

Return a customer-facing FAQ and a separate internal mapping from each answer to question IDs and evidence IDs. Include only a next step supported by the supplied terms. Work from the provided material without publishing changes.

Adapted for BanglaClaw from [Anthropic's content rewrite guidance](https://github.com/anthropics/knowledge-work-plugins/blob/0f9465302d18cc503f46846404d270678dc2e971/small-business/skills/seo-ai-visibility/reference/content_rewrite.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
