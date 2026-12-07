---
name: diagnose-app-calculation
description: "Trace a wrong total, date or formatted value through supplied application code using a local example."
triggers:
  - "trace this calculation error"
  - "হিসাবের ভুলটি ট্রেস করুন"
---

# diagnose app calculation

Write down the input, expected output, observed output and units. Identify each transformation from parsing to calculation to display. Compare the first differing intermediate value against the rule supplied by the user. Keep suspected causes tentative until a small local example distinguishes them. Use synthetic inputs, including a nearby case that already works.

Propose the smallest correction at the responsible stage. Preserve input precision and the stated rounding policy. If rounding order, timezone or locale is unspecified and changes the result, show the alternatives and identify the missing rule. Run the original and corrected examples when a local runtime is available. Report inputs, actual results and remaining uncertainty. Work with ordinary application logic and supplied data.

Adapted for BanglaClaw from [Anthropic's debug instructions](https://github.com/anthropics/knowledge-work-plugins/blob/5e504ae11498f2b8daa30d86b7dab97b2ecd8092/engineering/skills/debug/SKILL.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
