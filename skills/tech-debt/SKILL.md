---
name: tech-debt
description: "Rank evidenced maintenance problems in an authorized codebase."
triggers:
  - "technical debt audit"
  - "কারিগরি ঋণ পর্যালোচনা"
---

# tech debt

List each finding with its supplied file or observation and likely consequence. Score impact, risk and effort from 1 to 5 with reasons. Compute (impact + risk) × (6 − effort). With missing evidence, leave the score pending. Sort scored findings descending and show ties. For each priority item name the smallest repair and a verifiable acceptance check.

Adapted for BanglaClaw from [Anthropic's tech-debt instructions](https://github.com/anthropics/knowledge-work-plugins/blob/5e504ae11498f2b8daa30d86b7dab97b2ecd8092/engineering/skills/tech-debt/SKILL.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
