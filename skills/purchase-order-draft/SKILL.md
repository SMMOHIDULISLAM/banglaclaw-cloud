---
name: purchase-order-draft
description: "Convert approved quantities into a supplier-specific purchase order for review."
triggers:
  - "draft a purchase order"
  - "ক্রয়াদেশের খসড়া"
---

# purchase order draft

Start from the supplied approved quantities. Group lines by supplier and currency. Preserve internal and supplier SKU, pack size, unit of measure, unit price, quote reference and price date. Choose exactly one pricing basis per line: packs × price per pack or total units × price per unit. Flag a mismatch rather than multiplying packs by a unit price. Keep requested delivery dates distinct from vendor-confirmed dates.

Show line extensions, subtotal and separately documented discounts, taxes and freight. If a charge is unknown, mark the final total pending instead of treating it as zero. Do not combine currencies or invent PO numbers, addresses, terms, approvals or account codes. Keep substitutions and quantity changes pending separate approval. Return a clearly labeled draft for review; do not send, order, post or reserve stock.

Adapted for BanglaClaw from [Anthropic's inventory planner](https://github.com/anthropics/knowledge-work-plugins/blob/5e504ae11498f2b8daa30d86b7dab97b2ecd8092/small-business/skills/inventory-planner/reference/po_drafting.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
