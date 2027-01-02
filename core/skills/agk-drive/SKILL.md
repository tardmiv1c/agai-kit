---
name: agk-drive
description: The main entry point. Walk the project through its lifecycle checklist (S0 intake → S1 requirements → S2 architecture → S3 quality/security → S4 plan → S5 build → S6 release → S7 operate) for any IT system - ask the user the stage's questions, delegate drafting and review to subagents, run the deterministic gate checks, and stop for human approval. Use at the start of every session, when the user says "drive", "continue", "what next", "start a project", or describes a new system.
---

# agk-drive: the lifecycle walker

The checklist lives in `.agai-kit/lifecycle.toml`. The judge is `.agai-kit/bin/ai-gate`, a deterministic script; its result is final.
You **never** approve anything yourself. You never run `ai-gate approve`, `waive` or `adopt`, or start another agent to do it, and you never edit `docs/approvals.jsonl` (P-50).

In Codex and Claude Code, the main session is the **luna** router. It checks gates, asks the human for decisions, and verifies each delegated result. For a stage without a task handoff, use `agk-delegation-contract` and the role defaults in `.agai-kit/models.toml`. Give each specialist one bounded assignment. Keep the conversation and all further delegation in the main session.

## Each time
1. Run `.agai-kit/bin/ai-gate status` and read the current stage and its blocking reasons. Tell the user in 2–3 lines where the project is.
   - When human approval is pending, give the exact command printed by `request-approval` for the current tool. In Claude Code, this is `/agk-approve S1` for an S1 approval. In Codex with the trusted agai-kit prompt hook, this is `agk-approve S1` in chat, without a slash. In a terminal or without the hook, use `.agai-kit/bin/ai-gate approve S1` from the project root. Preserve any printed `--accept-adrs` argument.
   - When a successful approval arrives from the prompt hook or the human's shell, verify it with `ai-gate status` and begin the next eligible stage or task phase in that same turn. A successful approval is a continuation signal even without an accompanying question. If the repository does not confirm success, report the current blocker.
   - When a user supplies a plan or requirements as an attachment, identify the earliest stage whose document the attachment changes and follow the change-control procedure below when that document is already approved. Use the attachment to draft the stage documents. Confirm gate status through `ai-gate`, which requires a matching ledger entry for the repository content.
   - If status says the project is not adopted: help the user review `agai.toml`, then STOP and ask them to type `/agk-adopt <reason>`.
   - If status says the project already has code but is in mode "new": ask the user which it is before any S0 question. For a project in development they type `/agk-adopt <reason>`, which also switches the mode. Never edit `mode` yourself.
   - If status warns about the size of a document: propose moving closed history to `docs/archive/`. Do it only when the user agrees, because editing an approved document voids its approval.
2. Branch on the current stage (an adopted existing project starts at S5; list its tasks in `docs/04-plan.md` under `## Current milestone`):
   - **S0–S4, S6**: follow the stage procedure below.
   - **S5 Build**: for each milestone task that is not done, in plan order, run skill `agk-run-task`. Then go back to step 1.
   - **S7 Operate**: ask the S7 question, then use skill `agk-feedback-routing`. New requirements re-open S1 and S4: edit the docs, which voids their approvals, and walk the stages again.

## Stage procedure (S0–S4, S6)
1. Run `.agai-kit/bin/ai-gate start <S>`, which creates the document from its template if it is missing. Then `.agai-kit/bin/ai-gate questions <S>`.
2. **Find what is already known.** Read the earlier approved stage documents and PROJECT.md. For an existing system, ask **sol** for a bounded read-only assessment from the code and graph (`graphify query/explain`). Route requirements tradeoffs, architecture, milestone planning, and blockers that require judgment to **sol**, then bring any unresolved questions to the human.
3. **Ask the user only what is still unknown.**
   - At most 4 questions at a time; in Claude Code use the AskUserQuestion tool.
   - Offer concrete options and mark a recommended one when there is a sensible default.
   - Explain jargon in one line.
   - **Never invent an answer.** If something stays unknown, write it under `## Open questions` and say which later stage needs it.
4. **Write the document.**
   - Record the answers in the stage sections.
   - For larger formalization work, delegate to **terra** with a delegation contract: input = the stage document path + the earlier approved documents; output = the formal sections (FR/NFR tables and traceability); write access = that one stage document. Delegate ADRs and task creation to **sol** with their own allowed paths.
   - Small documents you write yourself (P-46).
5. Run `.agai-kit/bin/ai-gate check <S>` and fix every content reason. If the fix needs information, go back to step 3.
6. **Independent review** for stages with `review = true`:
   - Delegate to `reviewer`: "Review `<doc>` against the earlier approved stage documents and `.agai-kit/lifecycle.toml` goal for <S>. Write `Review verdict: PASS` or `BLOCK` plus findings into the document."
   - On BLOCK: fix the document, then review again.
   - After 2 BLOCKs: STOP and show the findings to the user.
7. Run `.agai-kit/bin/ai-gate request-approval <S>`.
   - On READY: give the user a short summary of the document (decisions, open questions, risks), then STOP with the exact approval command for the current tool.
   - On NOT READY: go back to step 5.
8. On successful human approval, run `ai-gate status` and continue with its next open stage. When a terminal approval runs outside the chat and the client does not forward its result, the prompt hook is the one-step path that carries the approval and continuation in the same turn.

## Stage-specific rules
- **S0**: the user chooses the profile (`lite`/`standard`/`critical`). It decides which sections are mandatory and how strict reviews are. In `critical`, every task gets the `reviewer` role.
- **S2**: every significant decision becomes an ADR (skill `agk-new-adr`). The human accepts the ADR inside the S2 approval. Each FR/NFR ID must appear in "Requirements traceability".
- **S3**: choose the code style profile (`.agai-kit/styles/fcis/languages/<lang>/STYLE.md`) and the exact test, lint and type commands. Copy them into PROJECT.md's Commands section; PROJECT.md is protected, so ask the user to confirm that edit.
- **S4**: every FR is either in the backlog or marked `deferred` with a reason. Create a task file for each task of the current milestone (skill `agk-new-task`). Spec and plan approval happen per task in S5.
- **S6**: use skill `agk-release-readiness` for `docs/releases/<milestone>.md`. After RELEASE, start the next milestone by editing `## Current milestone` in `docs/04-plan.md`, which re-opens S4 for approval.

## Changes after approval (change control)
A change to an approved document voids that approval. ai-gate then blocks every later stage and every code edit until the document is re-reviewed and re-approved. Before you edit, tell the user which stages or tasks will be re-opened: trace the FR/NFR IDs, and use `graphify affected` for code.

## Never
- Never skip a stage. Never write product code before S0–S4 pass; the edit hook blocks it anyway.
- Never use `ai-gate waive`. Only a human may waive a gate, with a reason, as an explicit exception.
- Never answer your own questions on the user's behalf. Never treat a subagent's PASS as approval.
