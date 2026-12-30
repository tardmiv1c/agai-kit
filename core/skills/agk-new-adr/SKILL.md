---
name: agk-new-adr
description: Create or update an Architecture Decision Record adr/ADR-NNN-*.md from templates/adr.md (sol only). Use when implementation cannot continue without an architectural decision, or the user asks for an ADR.
user-invocable: false
---

# agk-new-adr (sol only)

1. Choose the next ID with `ls adr/`. Copy `templates/adr.md` to `adr/ADR-NNN-<kebab-title>.md`. `Status: proposed`.
2. Context: only the constraint that forces the decision. Decision: unambiguous. List at least 2 alternatives, each with the reason it was rejected.
3. Fill in Consequences, Constraints introduced, Affected components, Related tasks.
4. Moving to `accepted` is a **human decision** (P-50). Ask for it, and record who decided and when.
5. When one ADR replaces another, fill in Supersedes / Superseded by on both files.
6. Add the ADR under **Applies** in the related task.
