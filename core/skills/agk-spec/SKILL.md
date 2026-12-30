---
name: agk-spec
description: Write, review, or check against a feature specification with acceptance criteria and its Draft→Review→Approved→Superseded lifecycle. Use when a task needs defined behavior, ACs, non-goals, or when code and spec may disagree.
user-invocable: false
---

# agk-spec (book Ch.06)

Templates: `templates/sdlc/spec.md` and `templates/sdlc/spec-review.md`. Rules: P-21 … P-23, P-50.

## Write
1. Start from the Intent and the Context Package. Fill in:
   - Purpose, Users, Scope, **Non-goals**
   - Functional requirements, non-functional constraints
   - **Acceptance criteria**: testable, numbered AC1…
   - Examples, edge cases, risks, open questions
2. A short spec can live inline in the task file. A larger one goes in `specs/<name>.md` and the task links to it.
3. Only a **human** approves: `/agk-approve T-NNN spec` (or `… S1` for the requirements document). The approval pins the content; any later edit voids it (P-50).

## Review (no implementation)
Use the spec review prompt. It checks for:
- unclear requirements
- missing ACs
- hidden scope
- contradictions
- missing non-goals
- security/privacy gaps
- context the reviewer needs

Output: a list of issues and a recommended status. Recommend only, never approve.

## Violation check (during or after implementation)
When code, a plan or a diff contradicts the Approved spec:
1. STOP.
2. Quote the violated section.
3. Ask for a revised plan.
4. Never accept it silently.

A new product decision updates the spec **first** (P-23).
