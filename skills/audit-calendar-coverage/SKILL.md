---
name: audit-calendar-coverage
description: "Identify missing expected reporting periods in a supplied dated extract."
triggers:
  - "find missing reporting periods"
  - "রিপোর্টের কোন তারিখ বাদ গেছে"
---

# audit calendar coverage

Ask for the inclusive reporting window, cadence, applicable timezone, expected groups and any closure or holiday exceptions. For an irregular event stream, ask whether even a zero-activity period should produce a record. Without that agreement report observed coverage only. Use supplied records locally.

Build the expected period set per group, including both boundaries and any entirely absent expected group. Convert timestamped events to the reporting timezone before assigning periods. Keep date-only labels as supplied. Remove agreed closures from expectations. Count distinct observed expected periods, periods with multiple rows, missing periods, invalid dates, and observations outside the expected set separately. Multiple observations are a data issue only if the expected grain permits one row. Return missing periods grouped into ranges where useful and coverage as observed expected periods divided by expected periods. For an empty expected set report coverage as undefined. Distinguish a missing record from confirmed zero activity and identify the next source to check.

Adapted for BanglaClaw from [Anthropic’s explore-data instructions](https://github.com/anthropics/knowledge-work-plugins/blob/0f9465302d18cc503f46846404d270678dc2e971/data/skills/explore-data/SKILL.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
