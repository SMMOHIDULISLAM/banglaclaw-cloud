---
name: draft-report-query
description: "Translate a reporting question and supplied schema into read-only analytical SQL with explicit grain and date boundaries."
triggers:
  - "draft a reporting query"
  - "রিপোর্টের SQL লিখুন"
---

# draft report query

Identify the SQL dialect, output grain, measure, date boundary and timezone. Map each column and join key to the supplied schema. If a required field or relationship is missing, name it and label any template placeholders. Work from supplied structures and synthetic examples.

Draft one read-only SELECT, using CTEs where they clarify the calculation. Preaggregate child records before joining independent one-to-many tables. Preserve requested entities without activity with a left join and place child filters where they retain those entities. Distinguish no matching rows from unknown amounts. Bind filter values using the dialect's parameter syntax and use a half-open time interval for timestamp ranges. Add a stable tie-breaker for top-N or latest-row requests.

Return the SQL, parameter meanings, one sentence defining a result row and a small expected-result check. Verify using a local synthetic fixture if a compatible engine is available. Identify the actual engine and any untested dialect assumption. Leave external databases untouched.

Adapted for BanglaClaw from [Anthropic's write-query instructions](https://github.com/anthropics/knowledge-work-plugins/blob/93a4bd1e3f6d2fcdb8a826e036fe4a2c2fa006c6/data/skills/write-query/SKILL.md). [Apache License 2.0](../../third-party/product-management-LICENSE.txt).
