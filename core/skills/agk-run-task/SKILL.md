---
name: agk-run-task
description: Drive one task file (tasks/T-NNN-*.md) through its lifecycle by repeatedly dispatching the role named in the task's NEXT handoff (sol/terra/luna/reviewer) at the requested effort, verifying each phase against the task file and git diff, and stopping at every human gate. Use when the user says "run task T-NNN", "continue T-NNN", or "/agk-run-task".
user-invocable: false
---

# agk-run-task: the automatic multi-model loop (you are **sol**, the parent)

Input: a task ID or path. Rules: AGENTS.md §0, §3, §9, §10. Judge: `.agai-kit/bin/ai-gate check T-NNN`. A failing gate blocks the task, whatever the task file says. Map each role to a model with `models.toml` (installed as `.agai-kit/models.toml`).

## Loop (max 6 iterations per invocation)

1. **Read the task file.** Not the chat. Note `Status`, `Current phase`, `Risk` and the `## Handoff` NEXT block.
2. **Route:**
   - **Status `planned`.**
     - Do the planning yourself (sol), using skills `agk-context-package` → `agk-spec` → `agk-plan`.
     - Run `ai-gate request-approval T-NNN spec`, then `… plan`, and STOP with the exact `! .agai-kit/bin/ai-gate approve …` command for the human.
     - Only after `ai-gate check` accepts the approvals, set Status `implementing` and the NEXT block.
   - **NEXT MODEL `human`.** Show the pending decision, with links to the evidence, and the exact `ai-gate approve` command. Then STOP. Never decide for the human, and never run `ai-gate approve` yourself.
   - **NEXT MODEL `sol`.** Do the phase yourself.
   - **NEXT MODEL `terra` / `luna` / `reviewer`.** Delegate to the subagent with that name, passing the model from models.toml and NEXT EFFORT as its effort. The prompt is **exactly** NEXT PROMPT; add nothing from the chat (P-45).
   - **Before you write any NEXT block (as sol):** pick the cheapest role that can do it (W-1). Mechanical work goes to luna even in a `Risk: high` task. Deferred LOW findings become a luna handoff, not part of the next terra step.
   - **Status `blocked`.** Read Blockers. If you as sol can resolve it (ADR, plan fix), do that. Otherwise STOP and ask the human.
   - **NEXT MODEL `none` / Status `done`.** Report and exit.
3. **Verify the subagent result.** Do not trust its summary (P-1, P-43). Check all of these:
   - The task file Status and Handoff changed, and Validation lists the exact commands and results.
   - `git status --porcelain` and `git diff --name-only` ⊆ Allowed files. Any other file is a violation: set Status `blocked` and STOP (P-10).
   - The claims are spot-checked. Re-run one cheap check yourself, for example the test command.
   - The NEXT block is valid (AGENTS.md §10).
   - Record any mismatch in the task under Review → "Unsupported AI claims found".
4. **Risk escalation.** If `Risk: high` or the profile is `critical`, the review phase must go to `reviewer`, not luna.
   After a reviewer PASS:
   - run `ai-gate request-approval T-NNN review`
   - STOP for the human
   - after the approval, the task moves to `publishing`: commit the Allowed files explicitly (the pre-commit hook verifies the gates), record the commit, then set Status `done`.
5. **Stop conditions:**
   - a human gate
   - a STOP output from a subagent
   - the same blocker twice in a row
   - a boundary violation
   - more than 2 revisions (P-16): RETURN TO PLANNING
   - 6 iterations reached
6. On stop, print the task's current NEXT block and a 3-line status: phase, evidence location, what the human must decide.

## Never
- Never commit, push, merge, release or approve. A human must approve in `publishing` first (P-50).
- Never pass secrets, the whole chat or unrelated files to a subagent.
- Never let a subagent edit AGENTS.md, PROJECT.md or agent config.
