---
name: compare-sitemap-canonicals
description: "Compare supplied sitemap entries with the canonical declarations captured for each listed page."
triggers:
  - "compare sitemap and canonical URLs"
  - "সাইটম্যাপ ও ক্যানোনিক্যাল ঠিকানা মেলান"
---

# compare sitemap canonicals

Use a saved sitemap and dated page captures or a supplied export. Distinguish sitemap index entries from page URLs. Record which child sitemaps and response stages were supplied. Mark omitted children as unexamined. Deduplicate repeated page URLs for counting while retaining their source locations.

Keep requested URL, final response URL and declared canonical targets in separate columns. Compare only supplied HTML head or HTTP Link evidence from the corresponding response. Resolve relative HTML targets against the effective document base; use the response URL for relative HTTP targets unless an explicit link context changes it. Preserve path case, query values and trailing slashes. Flag multiple conflicting targets, cross-domain targets, noindex directives and redirects separately. A mismatch may be intentional; request the intended preferred URL before proposing a sitemap edit. An unavailable capture leaves a row unverified. A partial capture cannot establish a missing declaration.

Report listed entries, distinct page URLs, comparable pages and findings with source IDs. Limit conclusions to declared preferences. Search-engine selection and live indexing require separate evidence. No crawling or submissions.

Fixture: a sitemap lists /bn twice and /en once. The captured /bn head points to /en; the /en capture is absent. Expect 3 entries, 2 distinct URLs, 1 comparable page, 1 cross-language mismatch for review and 1 unverified page.

Adapted for BanglaClaw from [Anthropic’s SEO audit instructions](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/marketing/skills/seo-audit/SKILL.md). [Apache License 2.0](../../third-party/product-management-LICENSE.txt).
