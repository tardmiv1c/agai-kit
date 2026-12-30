---
name: agk-controlled-task
description: Execute one approved plan step as a controlled edit - pre-implementation gate, baseline git state, edit only allowed files, diff review, evidence package. Use whenever implementing (terra/luna) a planned task.
user-invocable: false
---

# agk-controlled-task (book Ch.04, Ch.08)

Templates:
- `templates/sdlc/pre-implementation-gate.md`
- `templates/sdlc/controlled-execution-prompt.md`
- `templates/sdlc/diff-review-checklist.md`
- `templates/sdlc/evidence-package.md`

Rules: P-1, P-5, P-10 … P-13, P-31 … P-35.

1. **Pre-implementation gate.** Spec Approved, plan Approved, step defined, allowed files listed, checks defined. If any of these fails, do not implement: set `blocked` and route back to sol.
2. **Baseline.** Record `git status --porcelain` in the task. Unrelated changes mean STOP (P-31).
3. Set `Status: implementing`. Edit **only the allowed files**. No dependencies, no reformatting, no scope growth. No commit.
4. If you need another file, write the justification in Scope **before** you touch it. If it changes the intent: STOP and hand off to sol.
5. **Diff review** of your own work, against the checklist:
   - `git diff --name-only` ⊆ allowed files
   - every hunk maps to an AC
   - no unrelated edits
   - no secrets, no config, no AGENTS.md changes
   - the diff is small enough to review
6. **Evidence package** in the task's Implementation section:
   - changed files
   - the checks you ran, with **exact commands and real output**; "not run" if you did not run them (P-5)
   - AC-by-AC notes
   - boundary check
7. Apply the project style (PROJECT.md). Run its linter if one exists.
8. Write the handoff: usually `NEXT MODEL: luna` or `reviewer`, `NEXT PHASE: review`. Set Status to `reviewing`.
