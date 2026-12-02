---
name: claim-source-map
description: "Trace disputed claims to original sources and distinguish copies from corroboration."
triggers:
  - "trace a claim to its source"
  - "দাবির মূল উৎস যাচাই"
---

# claim source map

Build a claim-by-claim table from the supplied extracts. For each claim cite document ID, scope, effective date and whether the document reports primary evidence, repeats another source or proposes a change. Group mirrors with their original and preserve their IDs. Count independent origins only where provenance supports independence. Distinguish publication date from effective date. Describe conflicting values and the evidence needed to resolve them. A newer draft alone does not supersede an adopted decision. Give the best-supported wording for the requested date without inventing missing provenance.

Adapted for BanglaClaw from [Anthropic's knowledge-synthesis instructions](https://github.com/anthropics/knowledge-work-plugins/blob/7c79abd1e3d642ae1c56c128d65c9e818d121c33/enterprise-search/skills/knowledge-synthesis/SKILL.md). [Apache License 2.0](../../third-party/product-management-LICENSE.txt).
