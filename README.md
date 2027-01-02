# agai-kit: installation and usage

agai-kit is a development standard for building any IT system with AI agents. A main agent walks the project through a fixed checklist of stages, from requirements to release, and asks you questions along the way. It delegates drafting and reviews to subagents. Stages cannot be skipped until you approve them.

**The name** is pronounced *ağai-kit* (ah-GHAH-ee-kit; the Azerbaijani *ğ* is a soft "gh"). It is a play on words:
- **ağa**: a respectful form of address in Azerbaijani, like "sir"
- **AG**: the first two letters are also the initials of AIST Group
- **AI** + **kit**: what it is

## The short version

```sh
cd ~/projects/my-system && agai-kit      # guided: asks, shows what would change, installs
```

Then, in Claude Code, type `/agk` to see the commands:

| Type | What it does |
|---|---|
| `/agk-drive` | start or continue the work; the agent asks what it needs |
| `/agk-help` | help: where the project is, what waits for you, what to type |
| `/agk-approve` | approve what waits for you; add `S1` or `T-003` when several things wait |
| `/agk-waive S3 <reason>` | let a stage or a task gate through as a recorded exception |
| `/agk-adopt <reason>` | once, for a project that already has code |

---

## 1. Requirements

| Required | Recommended |
|---|---|
| Python 3.12+ | Claude Code (`claude`): primary tool |
| git | Codex CLI (`codex`): supported |
| | graphify: code knowledge graph |
| | uv: to run the kit's own tests |

## 2. Installation

**Step 1.** Verify the archive and unpack it to a permanent location, for example `~/tools`:

```sh
sha256sum -c agai-kit-<version>.tar.gz.sha256
mkdir -p ~/tools && tar xzf agai-kit-<version>.tar.gz -C ~/tools
```

**Step 2.** Put the command on your PATH once, then run it in the project folder:

```sh
ln -s ~/tools/agai-kit-<version>/bin/agai-kit ~/.local/bin/agai-kit
cd ~/projects/my-system
git init                       # only if it is not a git repository yet
agai-kit
```

It shows every change and asks before writing. For scripts, use the explicit form:
`agai-kit install . --tools claude,codex [--existing | --new] [--dry-run] [--take-over]`.

**A project that already has code, rules or hooks**
- Commit or stash your work first. The commit gate applies as soon as the kit is installed.
- Nothing is overwritten silently. If the kit needs a path that holds your file, it stops and lists it.
  `--take-over` (or "yes" in the guided install) backs the file up to `.agai-kit/backup/` and replaces it. The rules in your `AGENTS.md`, `CLAUDE.md` or `GEMINI.md` move into `PROJECT.md`, and your git hooks keep running from `.githooks/`.
- **It is recognised by itself.** With 5 or more tracked source files the kit installs as `mode = "existing"`. Use `--existing` for a smaller project and `--new` to walk S0–S4 anyway.
- The current code becomes the baseline: stages S0–S4 are not required, and the gates apply to new tasks only. Check `agai.toml`, then type `/agk-adopt <reason>`. That step stays yours: an agent must not decide which code is exempt from the gates.
- Installed as `new` by mistake? Type `/agk-adopt <reason>`. While no stage is approved, it also switches `agai.toml` to `existing` and lists the plan and decision documents it finds.
- List the tasks of the current milestone in `docs/04-plan.md` under `## Current milestone`.

**Step 3.** Commit the installed files. List them explicitly. Omit `.codex` if Codex was not selected, and omit `.agents` if neither Codex nor Gemini was selected.

```sh
git add AGENTS.md CLAUDE.md PROJECT.md agai.toml .agai-kit .claude .codex .agents .githooks templates tasks adr .gitignore .graphifyignore
git commit -m "Install agai-kit"
```

**Check.** `.agai-kit/bin/ai-gate status` should show stage `S0 Intake`.

## 3. Getting started

### Claude Code

From the project folder, start the interactive Luna router:

```sh
.agai-kit/bin/ai-next --tool claude
```

The launcher opens `/agk-drive` and resumes at the current stage. In the same session, type `/agk-drive` to continue. When a gate needs a decision, the router shows the changes or findings, the checks, and the available commands.

### Codex

From the project folder, start the interactive Luna router:

```sh
.agai-kit/bin/ai-next --tool codex
```

Codex reads `AGENTS.md` and uses the installed role agents. To run just the next phase of a task with the model and effort named in the handoff:

```sh
.agai-kit/bin/ai-next T-001 --tool codex
```

## 4. How the work flows

| Stage | What happens | What you do |
|---|---|---|
| **S0** Intake | What is built, for whom, why, and how critical it is | answer questions, choose the profile |
| **S1** Requirements | Functional (FR-…) and non-functional (NFR-…) requirements | answer, review the document |
| **S2** Architecture | Components, data, integrations, decisions (ADRs) | choose between options, review |
| **S3** Quality | Tests, Definition of Done, security, monitoring, risks | confirm the approach |
| **S4** Plan | Milestones and tasks; every requirement is planned or deferred | agree on priorities |
| **S5** Build | Per task: spec → plan → code → checks → review | approve the spec, the plan and the review |
| **S6** Release | Release checklist, rollback, monitoring | decide on the release |
| **S7** Operate | Feedback becomes new requirements and tasks | report problems and ideas |

Stage documents live in `docs/`, tasks in `tasks/`, architecture decisions in `adr/`.

The **profile** is chosen in S0 and sets how strict the process is:
- `lite`: internal tools, prototypes
- `standard`: regular production systems
- `critical`: money, safety, personal data, regulated domains

## 5. Approvals (only you can give them)

When a stage or task is ready, the agent stops and tells you what to type. Review the document. If you agree:

```
/agk-approve              the one thing that waits for you
/agk-approve S1           a stage
/agk-approve T-003        the next gate of a task: its spec, then its plan, then its review
```

Your name comes from `git config user.name`. In Claude Code, the slash commands are handled by a hook when you type them.
In Codex, review and trust the installed agai-kit hook in `/hooks`, then type `agk-approve S0` as a standalone chat message. The hook runs the approval and the agent continues in the same turn. Clients without the hook can use these commands from the project's terminal:

```sh
.agai-kit/bin/ai-gate approve S0
.agai-kit/bin/ai-gate approve T-003 plan
```

When S2 includes proposed ADRs, `request-approval S2` lists them explicitly in the command, for example `agk-approve S2 --accept-adrs ADR-001,ADR-002` in Codex. Review the decisions before using that command.

The agent can run `.agai-kit/bin/ai-gate request-approval` to check readiness. A plan you attach or describe as approved can guide the stage and task documents. To open a gate, review and approve the corresponding repository document so the ledger records the hash of that exact content.

- **If you disagree,** do not approve. Tell the agent what to change.
- **An approval is tied to the exact content.** If an approved document changes later, the approval no longer counts. That stage and every later one must be approved again, so no change slips through unnoticed.
- **Exceptions.** `/agk-waive S3 <reason>` or `/agk-waive T-003 plan <reason>` skips one gate, and the waiver is recorded.

## 6. Useful commands

In Claude Code, `/agk-help` answers most questions. In a terminal:

```sh
.agai-kit/bin/ai-gate help          # all commands, in plain words
.agai-kit/bin/ai-gate status        # where the project is and what blocks it
.agai-kit/bin/ai-gate check S2      # why a stage does not pass
.agai-kit/bin/ai-gate check T-003   # why a task is blocked
.agai-kit/bin/ai-gate questions S1  # the questions of a stage
```

## 7. When something is blocked

| Message | Cause | What to do |
|---|---|---|
| `product code cannot change before design is approved` | Stages S0–S4 are not approved | `/agk-drive` and complete them |
| `not in the Allowed files of any task in 'implementing'` | The file is not part of an approved task | Ask the agent to extend or create a task, then approve it |
| `human approval missing or outdated` | No approval, or the document changed after it | Review the document and type `/agk-approve` |
| `commit blocked` (on `git commit`) | Code without an approved review | Finish the task's review and type `/agk-approve T-NNN` |
| `TODO left in …`, `requirements not traced …` | The document is incomplete | Ask the agent to complete it (`/agk-drive`) |
| `no human has adopted its current settings` | `agai.toml` is new or was edited | Review it and type `/agk-adopt <reason>` |
| `CONFLICT … was edited locally` | You changed a file the kit owns | Move the change to `PROJECT.md`, or use `--take-over` |

## 8. Do not

- Edit `docs/approvals.jsonl` by hand. It is the approvals log, and it is append-only.
- Use `git commit --no-verify`, which bypasses the checks.
- Edit `AGENTS.md`, `CLAUDE.md`, `.agai-kit/`, `.claude/`, `.agents/` or `templates/`. They are managed by the kit.

Put your project's own rules (stack, test and lint commands, risk areas) in `PROJECT.md`. The agent fills it in during S3, and you confirm it.

## 9. Updating the kit

Unpack the new version next to the old one, then update the project:

```sh
~/tools/agai-kit-<new-version>/bin/agai-kit update ~/projects/my-system
```

Or run the new version's `agai-kit` in the project folder. An update never touches `PROJECT.md`, `agai.toml`, `docs/`, `tasks/` or `adr/`.
After an update, restart Claude Code so that it loads the new commands and hooks.

### Settings: `agai.toml`

| Section | What it sets |
|---|---|
| `mode`, `[documents]`, `[paths]` | baseline mode, and documents that may change without a task. They count only after `/agk-adopt` |
| `[git]` | whether an agent may `commit` and `push`: `allow`, `ask`, `deny`. Run `agai-kit update` after a change |
| `[evidence]` | evidence levels, and the ones a release needs |
| `[limits]` | when `status` warns that a state document is too large for an agent |

### CI

The local commit hook can be skipped with `--no-verify`. CI repeats its checks for every commit of a push or merge request:

```yaml
# .gitlab-ci.yml
agai-gate:
  image: python:3.13            # needs git
  variables: { GIT_DEPTH: "0" }
  script: python3 .agai-kit/bin/ai-gate ci
```

On GitHub, use `fetch-depth: 0` and pass `--range "$BASE..$HEAD"`. If `.agai-kit/` is not committed, run `bin/ai-gate ci` from a pinned copy of the kit instead.
CI finds skipped checks. It does not prove who approved: anyone who can push can also write the approvals log, so protect the branch and review changes to `docs/approvals.jsonl`.

## 10. Models

`.agai-kit/models.toml` maps each role to a model:
- `sol`: requirements, architecture, planning and blockers
- `terra`: main implementation
- `luna`: interactive routing, simple work and checks
- `reviewer`: reviews

The Luna router delegates one phase at a time and verifies the result against the task file and gate. To change the role models for all projects, edit `models.toml` in the kit and run `agai-kit update`.

## 11. Verifying the kit (for installers)

```sh
cd ~/tools/agai-kit-<version>
(cd core/lifecycle && uv run --no-project --with pytest python -m pytest -q tests)
(cd core/styles/fcis/languages/python && uv run --no-project --with pytest python -m pytest -q tests)
```

Expected result: all tests pass.

---

## Credits

Author: [tardmiv1c](https://github.com/tardmiv1c). Developed with AI agents:
- **Codex** (OpenAI): the concept, the book *AI Software Engineering* and the functional core approach that the kit is based on
- **Claude Code** (Anthropic): the kit itself

Main source of the book: the whitepapers of the [5-Day AI Agents: Intensive Vibe Coding Course with Google](https://blog.google/innovation-and-ai/technology/developers-tools/ai-agents-intensive-recap-2026/) (Google and Kaggle, June 2026):
- *The New SDLC With Vibe Coding*
- *Agent Tools & Interoperability*
- *Agent Skills*
- *Vibe Coding Agent Security and Evaluation*
- *Spec-Driven Production Grade Development in the Age of Vibe Coding*

Google and Kaggle are not affiliated with this project.
