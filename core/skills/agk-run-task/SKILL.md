---
name: agk-run-task
description: Drive one task file (tasks/T-NNN-*.md) through its lifecycle by repeatedly dispatching the role named in the task's NEXT handoff (sol/terra/luna/reviewer) at the requested effort, verifying each phase against the task file and git diff, and stopping at every human gate. Use when the user says "run task T-NNN", "continue T-NNN", or "/agk-run-task".
user-invocable: false
---

# agk-run-task: the automatic multi-model loop

Input: a task ID or path. Rules: AGENTS.md §0, §3, §9, §10. Judge: `.agai-kit/bin/ai-gate check T-NNN`. A failing gate blocks the task, whatever the task file says. Map each role to a model with `models.toml` (installed as `.agai-kit/models.toml`).

The main session routes work as **luna** in Codex and Claude Code. Apply `agk-delegation-contract` to each specialist. If a task handoff already names an agent, use its NEXT PROMPT verbatim. A delegated agent executes a phase and returns control to the parent.

## Loop (max 6 iterations per invocation)

1. **Read the task file.** Note `Status`, `Current phase`, `Risk` and the `## Handoff` NEXT block. Before dispatch, confirm that a high-risk or critical-profile review is routed to **reviewer**. Correct an inconsistent handoff before running the phase.
2. **Route:**
   - **Status `planned`.**
     - Send the missing planning work to **sol**, using skills `agk-context-package` → `agk-spec` → `agk-plan`. Use the sol defaults if there is no NEXT handoff for the planning work.
     - Run `ai-gate request-approval T-NNN spec`, then `… plan`, and STOP at each pending gate with the command printed for the current client.
     - Only after `ai-gate check` accepts the approvals, set Status `implementing` and the NEXT block.
   - **NEXT MODEL `human`.** Present the decision and commands using the format below. Never run `ai-gate approve` yourself.
   - **NEXT MODEL `sol` / `terra` / `luna` / `reviewer`.** Delegate to the named role with the model from `.agai-kit/models.toml` and NEXT EFFORT. The prompt is **exactly** NEXT PROMPT; add nothing from the chat (P-45). The parent may run deterministic checks and bounded mechanical luna work itself.
   - **Before you write any NEXT block:** pick the cheapest suitable role (W-1). Mechanical work goes to luna even in a `Risk: high` task. Route new scope and planning decisions to sol.
   - **Status `blocked`.** Read Blockers. Route technical judgment or an ADR or plan fix to **sol**. If a human decision or permission is missing, STOP and show the evidence.
   - **NEXT MODEL `none` / Status `done`.** Report and exit.
3. **Verify the subagent result.** Do not trust its summary (P-1, P-43). Check all of these:
   - The task file Status and Handoff changed, and Validation lists the exact commands and results.
   - `git status --porcelain` and `git diff --name-only` ⊆ Allowed files. Any other file is a violation: set Status `blocked` and STOP (P-10).
   - The claims are spot-checked. Re-run one cheap check yourself, for example the test command.
   - The NEXT block is valid (AGENTS.md §10).
   - Record any mismatch in the task under Review → "Unsupported AI claims found".
   - In Codex, close the completed agent thread after its result has been collected and verified. If Codex cannot close it from this client, report that the thread may need to be closed from the agent view.
4. **After a reviewer PASS:**
   - run `ai-gate request-approval T-NNN review`
   - give the review summary and decisions in step 6, then STOP for the human
   - after the approval, the task moves to `publishing`: commit the Allowed files explicitly (the pre-commit hook verifies the gates), record the commit, then set Status `done`.
5. **Stop conditions:**
   - a human gate
   - a STOP output from a subagent
   - the same blocker twice in a row
   - a boundary violation
   - after 2 revisions, any further change request goes to RETURN TO PLANNING (P-16)
   - 6 iterations reached
6. On reaching a review decision or another human gate, include the following in the same response, before the required NEXT block:
   - One line with the task, phase and verdict, followed by up to three bullets with the changes or blocking findings.
   - One line with the checks and the evidence location. Report skipped and failed checks accurately.
   - The command printed by `request-approval` when the gate is ready. At task review, also show `REQUEST CHANGES T-NNN` as a chat reply. On BLOCK, give only decisions available for that review, for example `RETURN TO PLANNING T-NNN` when the revision limit is reached.
   - Treat those review replies as decisions only when they come from the human. Record the decision in the task file, then use `agk-revision` for REQUEST CHANGES or route RETURN TO PLANNING to **sol**.

## Never
- Never commit, push, merge, release or approve. A human must approve in `publishing` first (P-50).
- Never pass secrets, the whole chat or unrelated files to a subagent.
- Never let a subagent edit AGENTS.md, PROJECT.md or agent config.
