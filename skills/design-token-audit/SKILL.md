---
name: design-token-audit
description: "Check supplied component styles against a token catalog."
triggers:
  - "audit design tokens"
  - "ডিজাইন টোকেন যাচাই"
---

# design token audit

Inventory each supplied component, state, property and value. Resolve aliases against the catalog and identify missing definitions, cycles and hardcoded values. For each candidate replacement verify both its value and semantic role across supplied themes. A shared color in one theme does not establish intent. List the smallest safe substitution, unresolved choices and states that still need visual checks. Cite the exact selector or component. Never infer global coverage from a sample.

Adapted for BanglaClaw from [Anthropic's source](https://github.com/anthropics/knowledge-work-plugins/blob/5e504ae11498f2b8daa30d86b7dab97b2ecd8092/design/skills/design-system/SKILL.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
