---
name: audit-sample-selection
description: "Select reproducible audit samples from an authorized, frozen population."
triggers:
  - "select an audit sample"
  - "নিরীক্ষার নমুনা বাছাই"
---

# audit sample selection

Record the population snapshot, period, unit, eligibility, order and unique IDs. Check for missing or duplicate IDs before selection. Use the supplied sample size and method; leave sufficiency to the reviewer. For systematic selection with an integral interval k=N/n, use the supplied one-based start in 1..k and take every kth eligible item. Document the start and interval, and flag any periodic pattern. If the interval is fractional, use an agreed method rather than silently rounding. For random selection use a reproducible draw without replacement with recorded seed and algorithm. Keep risk-targeted additions labeled separately, recording overlaps once. Return selected IDs, reasons and limitations. Do not extrapolate targeted results or imply the controls passed.

Adapted for BanglaClaw from [Anthropic's instructions](https://github.com/anthropics/knowledge-work-plugins/blob/7c79abd1e3d642ae1c56c128d65c9e818d121c33/finance/skills/audit-support/SKILL.md). [Apache License 2.0](../../third-party/product-management-LICENSE.txt).
