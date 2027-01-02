# Codex adapter (product example: verify against the current Codex docs, P-47)
- Codex reads `AGENTS.md` natively. No extra instruction file is needed.
- Skills are installed to `.agents/skills/<name>/SKILL.md`. Same SKILL.md format as Claude Code. **Verify:** the repo-level skills path in the current Codex docs.
- Start the interactive Luna router with `.agai-kit/bin/ai-next --tool codex`. It selects the model and effort from `.agai-kit/models.toml` → `[codex].luna` and opens `agk-drive`.
- Project-scoped agents in `.codex/agents/` set the role models. Dispatch the role named by NEXT with its effort, or the role default from `.agai-kit/models.toml` for work without a handoff.
- For a task phase outside the interactive session, use `.agai-kit/bin/ai-next T-NNN --tool codex`. It runs the requested phase headlessly with the model and effort from NEXT and the role mapping.
- Human approvals in chat: after installing or updating the kit, review and trust the agai-kit `UserPromptSubmit` hook in `/hooks`. Type `agk-approve S1` as a standalone chat message, without a slash. The hook records the approval and sends its result to Codex in the same turn so the agent continues with `agk-drive`.
- For S2 with proposed ADRs, use the exact command printed by `request-approval`, for example `agk-approve S2 --accept-adrs ADR-001,ADR-002`. The listed decisions and S2 are approved together after content checks pass.
- In clients without the hook, use `.agai-kit/bin/ai-gate approve S1` in a terminal. Codex continues when the client passes the successful command result to the conversation. An external terminal that does not forward results cannot wake the chat.
