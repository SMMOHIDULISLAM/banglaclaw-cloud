---
name: standup-update
description: "Turn engineering notes into a short daily team update."
triggers:
  - "draft a standup update"
  - "স্ট্যান্ডআপ আপডেট লিখুন"
---

# standup update

Use the supplied time window and notes. Under completed, describe only the milestone actually reached: an opened PR is a draft or review milestone, and merge, CI and deployment each need their own evidence. Deduplicate references to the same work. State today's intended outcome, then name each blocker and the smallest action that would unblock it. When notes omit blockers, say none were reported. Return a draft in the user's language.

Adapted for BanglaClaw from [Anthropic's source](https://github.com/anthropics/knowledge-work-plugins/blob/5e504ae11498f2b8daa30d86b7dab97b2ecd8092/engineering/skills/standup/SKILL.md). [Apache License 2.0](../../third-party/business-LICENSE.txt).
