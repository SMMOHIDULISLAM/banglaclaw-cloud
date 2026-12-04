---
name: chart-from-table
description: "Create a labeled chart from a supplied numeric table and check the plotted values."
triggers:
  - "chart this table"
  - "টেবিল থেকে চার্ট তৈরি করুন"
---

# chart from table

Identify the comparison, units, time span and row grain. Remove subtotal rows before aggregating detail and compute rates from compatible numerators and denominators. Preserve measured zeros; leave missing observations as gaps. For time series sort by actual period and show the missing periods explicitly. Use points where gaps would leave isolated observations invisible. Use a zero baseline for magnitude bars and consistent scales across comparable panels. Label axes, units and the source; make categories distinguishable without color alone.

Render a local chart using an available plotting tool when possible. Verify the saved file opens and check its plotted coordinates or bar heights against the source. Supply the chart with a short accessible description. If rendering is unavailable, return the chart specification and values, explicitly labeling it unrendered.

Adapted for BanglaClaw from [Anthropic's instructions](https://github.com/anthropics/knowledge-work-plugins/blob/93a4bd1e3f6d2fcdb8a826e036fe4a2c2fa006c6/data/skills/create-viz/SKILL.md). [Apache License 2.0](../../third-party/product-management-LICENSE.txt).
