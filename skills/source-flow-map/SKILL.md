---
name: source-flow-map
description: "Explain how a supplied authorized source excerpt processes one input."
triggers:
  - "trace this code path"
  - "কোডের কার্যপ্রবাহ দেখান"
---

# source flow map

Identify the entry point, input and relevant source revision if given. Trace the normal route and one boundary case through named functions in order. Cite file and line or the exact symbol for each branch, return and possible side effect. Distinguish a call attempt from a confirmed external effect. Stop at any missing implementation and state exactly which return or effect cannot be determined. Produce a read-only explanation and one harmless proposed check. Static inspection alone establishes no runtime outcome.

Adapted for BanglaClaw from [Anthropic's source](https://github.com/anthropics/knowledge-work-plugins/blob/5e504ae11498f2b8daa30d86b7dab97b2ecd8092/engineering/skills/code-review/SKILL.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
