---
name: agk-new-task
description: Create a new task file tasks/T-NNN-short-name.md from templates/task.md for a user request (sol only). Use when the user describes new work, a feature, a bug, or says "new task".
user-invocable: false
---

# agk-new-task (sol only)

1. Choose the next free ID: `ls tasks/ | sort`. Name the file `tasks/T-NNN-<kebab-name>.md`.
2. Copy `templates/task.md`. Fill in **Goal**, **Intent**, and the first draft of **Scope** (allowed, disallowed, non-goals).
3. Set **Risk**. It is `high` if the work touches auth, data/migrations, secrets, real-time paths or security.
4. Decide whether an architectural decision is needed. If it is, run `agk-new-adr` first and list the ADR under **Applies**.
5. Run skill `agk-context-package` to fill **Context**, `agk-spec` to draft the Spec + ACs, and `agk-plan` to draft the Plan.
6. Leave `Spec status: Draft`, `Plan status: Draft`, `Status: planned`.
7. Run `.agai-kit/bin/ai-gate request-approval T-NNN spec`. Write the Handoff with `NEXT MODEL: human`, with the exact `/agk-approve T-NNN spec` command, and STOP. The plan is approved the same way after the spec.
8. Never create a task that silently changes the intent of an existing active task.
