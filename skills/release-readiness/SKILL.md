---
name: release-readiness
description: "Assess evidence for a specific application release and its recovery plan."
triggers:
  - "release readiness"
  - "রিলিজ প্রস্তুতি যাচাই"
---

# release readiness

Identify the release revision, affected flow and change type. Record the evidence for build, review, schema compatibility, smoke test and rollback. Mark each verified, failed, pending or inapplicable with reason. Tie evidence to the release revision. For migrations check compatibility with the prior application and how to restore data. An old green build cannot verify the candidate. Recommend hold if a required check failed or lacks evidence. Give a specific verification step for each blocker and a measurable rollback trigger if a baseline or agreed limit exists. Produce a review only.

Adapted for BanglaClaw from [Anthropic's source](https://github.com/anthropics/knowledge-work-plugins/blob/5e504ae11498f2b8daa30d86b7dab97b2ecd8092/engineering/skills/deploy-checklist/SKILL.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
