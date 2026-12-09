---
name: plan-url-migration
description: "Map old website paths to final destinations and identify redirect defects before migration."
triggers:
  - "prepare a redirect map"
  - "পুরোনো URL স্থানান্তরের মানচিত্র বানান"
---

# plan url migration

Use the supplied old inventory, confirmed new content routes, content equivalences and proposed redirect rules. Preserve case, language and meaningful query parameters. Mark each source as retained, moved to a known equivalent, retired without replacement, or pending a content decision. Keep unrelated pages out of blanket homepage redirects.

Follow each rule to its end while tracking visited addresses. Flag loops, self redirects, chains, conflicting rules and missing destinations. Flatten chains only to confirmed equivalent content. Resolve cycles only when an authoritative final route is supplied. Check that a revised destination is a content route with no outgoing redirect. Keep different locales and query variants separate unless equivalence is established.

Return a draft mapping, unresolved rows and representative verification cases. Identify internal links and sitemap entries that should point directly to final content. Mark proposed HTTP statuses, canonical tags and deployed behavior unverified until measured. Work from the supplied records without changing a site.

Adapted for BanglaClaw from [Corey Haines's site architecture guidance](https://github.com/coreyhaines31/marketingskills/blob/b985a4d730746020a35e0cc5b40b41ce09b296d4/skills/site-architecture/references/platforms-and-migration.md). [MIT License](../../third-party/market-LICENSE.txt).
