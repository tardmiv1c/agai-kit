---
name: agk-feedback-routing
description: Turn post-release feedback (bug report, user confusion, new requirement, check gap, release issue) into a feedback record and a routed next artifact instead of an ad-hoc patch. Use when feedback, incidents or bug reports arrive.
user-invocable: false
---

# agk-feedback-routing (book Ch.12, Appendix A)

Template: `templates/sdlc/feedback-record.md`. Rule: P-51.

1. Record the source and what happened, with evidence: log lines and reproduction steps. Redact secrets and PII.
2. Classify it as BUG, CONFUSION, NEW REQUIREMENT, CHECK GAP or RELEASE ISSUE.
3. Route it:
   - BUG → a new task with a failing test first
   - CONFUSION → a docs or UX task
   - NEW REQUIREMENT → a spec change, then a task
   - CHECK GAP → a check or test task
   - RELEASE ISSUE → a release-checklist item and a task
4. Only sol creates the task (`agk-new-task`). Never patch directly from feedback.
