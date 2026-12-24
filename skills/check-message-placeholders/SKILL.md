---
name: check-message-placeholders
description: "Compare named substitution fields in pairs of translated interface messages."
triggers:
  - "check translation placeholders"
  - "অনুবাদের প্লেসহোল্ডার যাচাই করুন"
---

# check message placeholders

Use supplied source and translation strings paired by message ID. Establish the placeholder grammar from the project. For Python-style simple named fields such as {count}, compare case-sensitive names and multiplicities, allowing reordering. The optional bundled checker accepts a JSON list of records with id, source and translation on standard input: run python3 check_fields.py from this skill directory. It uses the standard library and returns one JSON result per record in a single list. A missing translation is distinct from an empty translation.

Review missing, extra or renamed fields against the intended meaning. Escaped braces represent literal text. Complex formatting, positional arguments, ICU plurals and other grammars require their own parser. Use the checker only with confirmed Python brace-format syntax. Report unsupported records for manual review. Even identical fields can appear in the wrong semantic role: read the translated sentence before accepting it. Keep source wording and suggested corrections separate.

Fixture: “{agent} sent {count} files” and “{count}টি ফাইল পাঠিয়েছেন {agent}” have matching fields. Replacing {count} with {total} requires a correction.

Adapted for BanglaClaw from [Anthropic’s ux-copy guidance](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/design/skills/ux-copy/SKILL.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
