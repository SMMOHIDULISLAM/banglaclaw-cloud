---
name: reconcile-intercompany-balances
description: "Match reciprocal balances between related entities and explain residuals before consolidation."
triggers:
  - "match intercompany balances"
  - "গ্রুপ কোম্পানির পারস্পরিক হিসাব মেলান"
---

# reconcile intercompany balances

Use supplied period-end balances from both entities, an account mapping, and an agreed sign convention. Match entity, counterparty, document reference, period and currency. Convert credits to negative amounts only if the input convention requires it. Normalize the reversed counterparty direction before matching. Deduplicate identical source rows by stable ID and flag conflicting copies. Preserve ambiguous many-to-many matches for review.

For each reciprocal pair report signed receivable, signed payable and their sum. Show gross unresolved items even if their net is zero. A missing extract is unknown. A documented one-sided item in two complete extracts is unmatched. Compare transaction currency first when supplied. Keep reporting currencies separate unless the rate, date and translation basis are documented. Use supplied posting dates to distinguish timing from a confirmed error. Cite records and state what would clear each difference. Give a review schedule only; do not post eliminations.

Fixture: A records BDT 100 receivable on X and 50 on Y. B records BDT 90 payable on X and 60 on Y. With payables normalized as credits, X leaves +10 and Y leaves −10. The net is zero but two items remain open, with gross absolute differences of BDT 20.

Adapted for BanglaClaw from [Anthropic’s reconciliation workflow](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/finance/skills/reconciliation/SKILL.md). [Apache License 2.0](../../third-party/product-management-LICENSE.txt).
