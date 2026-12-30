# TASK: T-NNN-short-name

Status: planned
<!-- planned | implementing | reviewing | publishing | done | blocked -->

Current phase: planning
<!-- planning | implementation | review | publishing | none -->

Owner: sol

Risk: low
<!-- low | high. High = auth, data/migrations, secrets, real-time path, security → reviewer role mandatory -->

## Goal

Describe the required end state briefly and clearly.

## Intent

What should change, and why? (skill: agk-context-package / templates/sdlc/intent.md)

## Context

Context Package. Include only the context needed for this task: source of truth, authority (binding/supporting/archive/untrusted), graph nodes used, missing context, and what NOT to do.
Do not reproduce conversation history.

## Scope

Allowed files/components:
- ...

Disallowed files (never touch):
- AGENTS.md, PROJECT.md, agent/tool config, .env*, CI config
- ...

Out of scope / non-goals:
- ...

If more files must be modified, record the justification here **before** modifying them.

## Applies

Relevant ADRs:
- none

Style: see PROJECT.md

Read only the ADRs listed here, unless the task needs architectural analysis.

## Constraints

- ...

## Spec

<!-- Approval is recorded ONLY by the human: /agk-approve T-NNN spec.
     It pins Goal + Scope + Spec + Acceptance criteria + User story + Scenarios. Editing them afterwards voids it. -->

Spec: inline below / specs/<name>.md

## Acceptance criteria

- [ ] AC1: ...
- [ ] AC2: ...
- [ ] AC3: ...

## User story

Optional. Use only for externally observable behavior.

As a ...
I want ...
So that ...

## Scenarios

Optional. Use Gherkin only when it makes behavioral acceptance clearer.

Scenario: ...
  Given ...
  When ...
  Then ...

## Planning

<!-- Approval: /agk-approve T-NNN plan (pins this section). -->

Plan (each step → AC):

1. ... (AC1)
2. ... (AC2)
3. ... (AC3)

Checks expected (must be able to fail):
- ...

Stop conditions:
- ...

Rollback notes:
- ...

## Implementation

Baseline git status:
- ...

Completed:
- none

Modified files:
- none

New artifacts:
- none

Boundary check (git diff --name-only vs Allowed files):
- not run

Validation (exact commands + results; "not run" if not run):
- none

Important notes:
- none

## Review

Check report (per AC: PASS / FAIL / UNCLEAR / NOT CHECKED):

| AC | Check (command / manual) | Result | Evidence |
|---|---|---|---|
| AC1 | | NOT CHECKED | |

Revisions (max 2; each: one sentence, classification BUG/SPEC GAP/SCOPE CHANGE/CHECK GAP/REVIEW CONCERN, regression result):
- none

Reviewer verdict: pending
<!-- reviewer role writes PASS or BLOCK here, then findings: file:line + evidence + rule ID -->

Unsupported AI claims found:
- none

Evidence level reached (source / package / installed / field), and the build it was reached on:
- none

Not proven:
- none

<!-- Human review decision: APPROVE = /agk-approve T-NNN review;
     otherwise REQUEST CHANGES / REJECT / RETURN TO PLANNING is written here by the human. -->

## Publishing

Release checklist: templates/sdlc/release-checklist.md (or N/A + reason)

<!-- Release is decided per milestone at stage S6 (docs/releases/<milestone>.md). -->

Commits:
- none

Tag:
- none

Push:
- none

## Remaining work

Proposed follow-ups (not implemented):
- none

## Blockers

- none

## Open questions

- none

## Handoff

Last completed phase:
- none

Important notes for the next phase:
- none

NEXT MODEL:
NEXT PHASE:
NEXT EFFORT:
NEXT PROMPT:
