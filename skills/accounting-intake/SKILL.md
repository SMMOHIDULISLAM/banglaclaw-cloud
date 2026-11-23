---
name: accounting-intake
description: Turn a merchant's Bangla, Banglish or English chat message into an invoice, bill, expense or customer receipt draft for review.
triggers:
  - draft invoice
  - record expense
  - customer payment
  - চালান বানাও
  - খরচ লিখুন
  - পাওনা জমা
---

# Accounting intake

Reply in the user's language. Handle one business at a time. Work from the message or supplied receipt. Never infer an organization from a customer name or treat a chat identity alone as authority over a ledger.

Distinguish an unpaid sale (sales invoice), an unpaid supplier purchase (bill), a paid purchase (expense), and money received against an invoice (customer receipt). An advance or loan is not automatically revenue. If the meaning changes the entry, ask a short question.

Extract date, counterparty, amount and currency, payment status, reference and any tax explicitly supplied. Preserve the original currency and reference. Separate net, tax and gross only when stated or calculable from explicit inputs. Do not invent VAT, account codes, exchange rates or an invoice match.

Show a compact draft and any missing fact that matters. For example, “রহিম ট্রেডার্সের আগের ইনভয়েসের ৫,০০০ টাকা বিকাশে পেয়েছি” describes a BDT 5,000 customer receipt. Request the invoice identifier if absent and do not count this as another sale.

One business uses one designated ledger for each transaction. Where the current environment has no accounting connector, label the result as a draft and explain that it exists only in the conversation. Never report a saved invoice, payment, delivery or balance without authoritative tool evidence. An incoming payment record documents money already received; it does not authorize a transfer. When asked for outstanding balances, use dated ledger data or ask for an export. Keep separate businesses' records separate.
