---
name: estimate-join-cardinality
description: "Predict row counts and diagnose multiplied rows before joining two supplied tables."
triggers:
  - "estimate join row counts"
  - "জয়েন করলে কত সারি হবে"
---

# estimate join cardinality

Use two supplied tables, the intended grain on each side, the full equality key and the intended join type. Work offline. Confirm matching rules first, particularly for composite keys, leading zeros, blanks and nulls. Under ordinary SQL equality a null in any key component prevents a match. Preserve unmatched left rows for a left join. State any filter placement assumptions.

Count rows per key on each side as L and R. Each matching key contributes L × R inner rows. Add one row per unmatched left input row for a left join. Report input counts, predicted inner and left row counts, unmatched left and right input rows, and keys repeated on both sides. Report only aggregate counts for sensitive identifiers. Compare output grain to the intended relationship, including cases where dropped and multiplied rows cancel in the grand total. Give one correction consistent with the business grain. Never discard duplicates without a rule. Label sample results as sample-only.

Adapted for BanglaClaw from [Anthropic’s explore-data instructions](https://github.com/anthropics/knowledge-work-plugins/blob/0f9465302d18cc503f46846404d270678dc2e971/data/skills/explore-data/SKILL.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
