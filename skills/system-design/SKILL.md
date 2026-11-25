---
name: system-design
description: "Design a service around its constraints and failure modes."
triggers:
  - "design a system for"
  - "সিস্টেম ডিজাইন করুন"
---

# system design

Start with one concrete user journey, the workload and constraints. Sketch component boundaries and trace a request through storage and recovery. Specify the API inputs, outputs, validation and retry behavior. For repeated deliveries, identify the idempotency key and where it is enforced. Compare the simplest viable design with one alternative and state which measured change would justify revisiting it.

Adapted for BanglaClaw from [Anthropic's system-design instructions](https://github.com/anthropics/knowledge-work-plugins/blob/5e504ae11498f2b8daa30d86b7dab97b2ecd8092/engineering/skills/system-design/SKILL.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
