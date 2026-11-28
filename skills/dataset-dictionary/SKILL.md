---
name: dataset-dictionary
description: "Document the grain, fields and candidate keys of a supplied dataset."
triggers:
  - "build a data dictionary"
  - "ডেটা ডিকশনারি তৈরি করুন"
---

# dataset dictionary

State the sample size, column count and intended unit of observation if supplied. For each column record observed representation, likely role, units if documented, missing count and distinct nonmissing count. Keep identifiers as strings when leading zeros matter. Distinguish declared keys from observed sample uniqueness. Check candidate composite keys on the supplied rows and flag repeats. Mark links to unseen tables unverified. Deliver the dictionary and the smallest question needed to settle an unknown field meaning. Do not print sensitive example values.

Adapted for BanglaClaw from [Anthropic's source](https://github.com/anthropics/knowledge-work-plugins/blob/5e504ae11498f2b8daa30d86b7dab97b2ecd8092/data/skills/explore-data/SKILL.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
