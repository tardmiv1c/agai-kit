# Codex adapter (product example: verify against the current Codex docs, P-47)
- Codex reads `AGENTS.md` natively. No extra instruction file is needed.
- Skills are installed to `.agents/skills/<name>/SKILL.md`. Same SKILL.md format as Claude Code. **Verify:** the repo-level skills path in the current Codex docs.
- Model switching: `.agai-kit/bin/ai-next T-NNN --tool codex` runs `codex exec -m <model> -c model_reasoning_effort=<effort>` from `.agai-kit/models.toml` → `[codex]`.
- Interactive use (your original workflow): copy NEXT PROMPT into a new session with `/model` set to the NEXT MODEL.
