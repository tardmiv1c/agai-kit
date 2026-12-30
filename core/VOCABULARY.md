# Vocabulary (fixed terms and status values)

The words below have exactly one meaning in this repository. Source: the book's glossary (book.txt L17926–18089), Ch.13 L13129–13465, and Multi-model Protocol v1.0.

## Status values (use exactly these)
| Where | Values |
|---|---|
| Task status (W-3) | `planned` `implementing` `reviewing` `publishing` `done` `blocked` |
| Spec / Plan status | `Draft` `Review` `Approved` `Superseded` |
| ADR status | `proposed` `accepted` `superseded` `rejected` `deprecated` |
| Check / gate result | `PASS` `FAIL` `BLOCKED` `NOT APPLICABLE` (requires a reason) `NOT CHECKED` |
| Per-AC verification | `PASS` `FAIL` `UNCLEAR` `NOT CHECKED` |
| Implementation decision | `ACCEPT` `REVISE` `REJECT` `ROLLBACK` `RETURN TO PLANNING` |
| Reviewer verdict | `PASS` `BLOCK` |
| Review decision (human) | `APPROVE` `REQUEST CHANGES` `REJECT` `RETURN TO PLANNING` |
| Release decision (human) | `RELEASE` `HOLD` `RETURN TO REVIEW` `RETURN TO PLANNING` |
| Delegation result | `ACCEPT` `REVISE` `REJECT` `STOP` |
| Revision classification | `BUG` `SPEC GAP` `SCOPE CHANGE` `CHECK GAP` `REVIEW CONCERN` |
| Feedback classification | `BUG` `CONFUSION` `NEW REQUIREMENT` `CHECK GAP` `RELEASE ISSUE` |
| Context authority | `binding` `supporting` `archive` `untrusted` |
| Risk status | `OPEN` `MITIGATED` `ACCEPTED` |
| Command risk class | `read-only` `modifies-local` `installs-deps` `deletes-data` `changes-system` `contacts-external` |

## State ladder of a change
Implemented → Verified → Reviewed → Merged → Deploy-ready → Deployed → Observable → Feedback-ready.
Each step needs its own evidence. "Production-ready" is never implied by an earlier step.

## Evidence levels (`agai.toml` `[evidence]`)
| Level | Proven on |
|---|---|
| `source` | the commit: tests, lint, types, review |
| `package` | the built artifact, outside the source tree |
| `installed` | the same artifact, running in the target or staging environment |
| `field` | real users, devices or traffic |

A simulator or emulator never gives `field`. A lower level never proves a higher one.

## Terms
- **Baseline**: the commit at which a human adopted an existing project (`/agk-adopt`). Gates apply to work after it.
- **Agent**: LLM + role + goal + context + tools + workflow. It owns a bounded goal and its result.
- **Subagent**: an agent working on a goal delegated by a parent. It is defined by delegation, not by model size.
- **Parent agent**: the delegator. It stays responsible for the result.
- **Skill**: a reusable procedure, loaded on demand. It owns no goal; an agent applies it to a goal.
- **Plugin**: an installable extension package. It is third-party code and goes through the review gate.
- **Tool**: a specific action or capability, e.g. read a file or run tests.
- **MCP**: a protocol that connects tools and context. It is not a multi-agent workflow.
- **Orchestration**: coordinates agents, tools, evidence, stops and decisions. It owns no goal and creates no human authority.
- **Context Package**: a curated briefing for one step. It points to the source of truth and does not replace it.
- **Source of truth**: the binding artifact, e.g. an Approved spec, accepted ADR, task file or code.
- **Evidence**: verifiable output linked to a source of truth: a diff, command output, test result or file:line.
- **Evidence package**: baseline status, changed files, diff, check output, AC comparison, boundary check, AI summary vs diff, decision.
- **Check report**: per-AC results plus the commands and outputs that support them.
- **Review packet**: what a human reviewer needs: change, evidence, risks, non-goals, requested decision.
- **Release checklist**: gates, environment, observability, rollback, risks, release notes, feedback plan, decision.
- **Stop condition**: a predefined situation in which work halts with the STOP format.
- **Permission boundary**: what read, write, network, shell, credential and delegation rights are granted.
- **Least privilege**: grant only what the bounded subgoal needs.
- **Delegation contract**: parent goal, delegated goal, inputs, excluded inputs, permissions, required output and evidence, stops.
- **Hidden delegation**: delegation that does not appear in the execution evidence. Forbidden.
- **Recursive delegation**: a subagent that delegates further. Forbidden by default.
- **Third-party review gate**: provenance, permissions, injection and pin review before any external resource is used.
- **Revision**: one bounded fix inside the task, describable in one sentence. At most 2.
- **Regression**: a previously passing AC that now fails.
- **Rollback**: returning to a known good state. A destructive rollback needs a human.
- **Tier / role**: sol / terra / luna / reviewer. These are abstract roles; `models.toml` maps them to models.
- **Effort**: reasoning depth, `low|medium|high|xhigh|max`. It is chosen separately from the model.
