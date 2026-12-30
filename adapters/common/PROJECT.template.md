# PROJECT: {{PROJECT_NAME}}

Project-specific rules. **Binding.** Read this after AGENTS.md and before any task.
Owned by the project; `agai-kit update` never overwrites it. Changes need a human (P-35).

## Purpose
- TODO: one paragraph. What the product does and for whom.

## Stack
- Language(s): TODO
- Frameworks / runtime: TODO
- Data stores / brokers: TODO

## Style
- Manifesto: `.agai-kit/styles/fcis/MANIFESTO.md`
- Language profile(s): `.agai-kit/styles/fcis/languages/TODO/STYLE.md`
- Core (pure) packages: TODO, e.g. `src/<pkg>/domain`
- Real-time / hot paths where in-place mutation is allowed: TODO or none

## Commands (exact; used as evidence)
- Install: TODO
- Tests: TODO
- Lint: TODO (+ style linter)
- Types: TODO
- Run: TODO

## Risk areas (Risk: high → reviewer mandatory)
- auth, secrets, data/migrations, real-time paths, TODO

## Knowledge graph
- Own graph: `graphify-out/graph.json`. It is refreshed by the `.githooks/post-commit` hook (`graphify update .`).
- Query: `graphify query "<question>" --budget 1500`, `graphify explain "<node>"`, `graphify affected "<symbol>"`.
- Read-only sibling graphs (never write to them):
  - TODO name: `/abs/path/graphify-out/graph.json`

## Protected files (never edit without an explicit task)
- AGENTS.md, PROJECT.md, agai.toml, CLAUDE.md, GEMINI.md, .claude/**, .agents/**, .agai-kit/**, templates/**, .env*, CI config
