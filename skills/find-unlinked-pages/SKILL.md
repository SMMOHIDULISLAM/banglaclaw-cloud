---
name: find-unlinked-pages
description: "Use a supplied page inventory and saved internal-link graph to find pages without incoming links and disconnected groups."
triggers:
  - "find pages without incoming links"
  - "কোন পৃষ্ঠায় ভেতর থেকে লিংক নেই দেখুন"
---

# find unlinked pages

Work offline from an in-scope inventory, explicit entry pages, and a dated set of internal page-to-page hyperlinks. Resolve relative destinations using each source document's effective base. Track aliases only where the supplied evidence establishes equivalence. Remove duplicate edges, self-links and fragment-only links to the same page before counting distinct referring pages. Sitemap membership and external referrals are separate evidence.

Calculate inbound page counts and independently traverse the directed graph from the entry pages. A pair linking only to each other can have positive counts and still be unreachable. Report entry pages separately, even if their inbound count is zero. Keep unknown destinations, intentionally excluded pages and sources missing from the extract visible. A partial crawl supports “no incoming link observed” or “unreachable in this graph” only. Do not claim a sitewide orphan without a complete inventory and link coverage.

Return page, referring-page count, reachability, scope limitation and one relevant linking opportunity if supplied content supports it. Keep proposed edits in a draft.

Fixture: Home links to Shop twice; Shop links only to itself. Guide and FAQ link only to each other. Contact has no edges. With Home as the entry, Shop has one referring page and is reachable. Guide and FAQ each have one referring page and are unreachable. Contact has none.

Adapted for BanglaClaw from [Anthropic’s SEO audit instructions](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/marketing/skills/seo-audit/SKILL.md). [Apache License 2.0](../../third-party/product-management-LICENSE.txt).
