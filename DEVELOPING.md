# agai-kit: a portable AI development standard

This kit turns three sources into configuration for AI coding agents:
- **the book** *AI Software Engineering*: its AI SDLC, gates, evidence rules and delegation (the book is not published here)
- **the Multi-model Workflow Protocol**: sol/terra/luna roles, the task file as shared state, NEXT handoffs
- **the FCIS manifesto**: code style, as a language-neutral manifesto plus per-language profiles

It is not tied to any project or AI tool. Claude Code, Codex and Gemini are supported through thin adapters.
**Self-contained:** using it needs none of the source documents. Everything an agent needs is in the kit.

## How it works: one guided, enforced flow
1. **`/agk-drive`**: the main agent (sol) walks the lifecycle checklist for any IT system:
   **S0 Intake → S1 Requirements → S2 Architecture → S3 Quality/Security/Ops → S4 Plan → S5 Build → S6 Release → S7 Operate**.
   At each stage it asks you the stage's questions, writes the document, delegates the formal drafting (terra) and an independent review (reviewer), and runs the gate check.
2. **You approve** by typing `/agk-approve`. Agents are forbidden to approve.
   The approval pins the document's sha256. Editing the document later voids the approval and re-closes every later gate.
3. **S5 Build**: the same loop per task: spec → plan → implement → check → review. Your approvals are needed for the spec, the plan and the review. Models switch automatically by role (`/agk-run-task`).
4. **Fool-proofing:** `ai-gate` is a script, not an AI.
   - The Claude Code edit hook blocks product-code edits before S0–S4 are approved, or outside an approved task's Allowed files.
   - The git pre-commit hook blocks commits without a reviewed and approved task, for every tool and every person.
   - The approvals log is append-only.
   - `ai-gate status` always shows where the project is and what blocks it.

## Layout
| Path | What |
|---|---|
| `core/PROTOCOL.md` | always-loaded rules, which become the project's `AGENTS.md` |
| `core/lifecycle/lifecycle.toml` | the S0–S7 checklist: questions, documents, checks per stage |
| `bin/ai-gate` | deterministic gate keeper (status, checks, human approvals, edit/commit hooks) |
| `core/templates/project/` | stage documents (intake, requirements, architecture, quality, plan, release) |
| `core/VOCABULARY.md`, `core/SOURCES.md` | fixed terms and statuses; rule → book line traceability |
| `core/skills/*/SKILL.md` | 23 on-demand procedures (Agent Skills format); entry point `agk-drive` |
| `core/templates/` | task and ADR templates + 30 change-level SDLC templates in `sdlc/` |
| `core/styles/fcis/` | `MANIFESTO.md` (principles FC-01..17), `FIT-MATRIX.md`, `languages/<lang>/STYLE.md` (9 languages), Python `fcis_lint.py` |
| `models.toml` | role → model + effort, per tool (the only place model names live) |
| `adapters/` | claude (CLAUDE.md, role subagents, settings, human-only commands `/agk-approve` `/agk-waive` `/agk-adopt` `/agk-help`), codex, gemini, common (PROJECT template, graph hook) |
| `bin/agai-kit` | `install <project> --tools claude,codex,gemini` / `update <project>` |
| `bin/ai-next` | runs the next phase of a task headless with the model its handoff names (Codex/Gemini/Claude) |
| `bench/` | the 2×2 benchmark, used as the reference point for the adoption decision |

## Use
```sh
~/agai-kit/bin/agai-kit install ~/myproject --tools claude,codex   # then fill in PROJECT.md
# Claude Code:  /agk-drive            (and approve with /agk-approve; help: /agk-help)
# Codex:        .agai-kit/bin/ai-next T-001 --tool codex --loop 4
~/agai-kit/bin/agai-kit update ~/myproject                         # after changing the kit
```

## Bundle (move to another machine or team)
```sh
~/agai-kit/bin/agai-kit bundle                      # -> dist/agai-kit-<version>.tar.gz + .sha256
tar xzf agai-kit-<version>.tar.gz -C ~/tools      # on the target machine
~/tools/agai-kit-<version>/bin/agai-kit install ~/new-project --tools claude,codex
```
The bundle contains only what the process needs: `bin`, `core`, `adapters`, `models.toml`, `bench`, README and VERSION.
The source texts (the book and the original FCIS manifesto) are not part of this repository.
Requirements on the target machine: Python 3.12+ and git. Optional: graphify (knowledge graph), uv (tests and bench), and the AI CLIs.

## Training (onboarding from zero)
The book's learning project TaskFlow and its labs are **training material**. They are not part of the standard.
Use skill `agk-roadmap-selection` to choose a path for a person. The labs themselves are in the book, which is not published here.
The kit's templates have the book's examples replaced with placeholders.

## Tests
```sh
cd core/styles/fcis/languages/python && uv run --no-project --with pytest python -m pytest -q tests
cd core/lifecycle && uv run --no-project --with pytest python -m pytest -q tests   # enforced flow, installer, CI, commands
python3 bench/run.py --suite taskflow --cells A0,A3 --tool reference   # benchmark self-test
```
