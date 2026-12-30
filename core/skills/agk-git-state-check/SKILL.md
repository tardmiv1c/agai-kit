---
name: agk-git-state-check
description: Check and record git state before and after AI work (clean baseline, unrelated changes, changed-files vs allowlist, staged diff). Use at the start of implementation, before commit, and whenever the working tree looks unexpected.
user-invocable: false
---

# agk-git-state-check (book Ch.02–04, Ch.08)

1. `git status --porcelain` and `git log --oneline -3`. Record both in the task as the baseline.
2. If there are changes the task does not explain: STOP. Do not restore or stash anything until you have read `git diff` for them and the human has decided (P-31).
3. After an edit: `git diff --name-only` compared with Allowed files. Anything extra is a violation (P-10).
4. Before a commit, in publishing, only after human approval:
   - `git add <explicit files>`, never `git add .`
   - `git diff --cached --stat`, then check it matches the accepted files
5. If the git identity is missing, do not invent one. Report it.
