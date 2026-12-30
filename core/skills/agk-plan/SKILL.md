---
name: agk-plan
description: Turn an Approved spec into a bounded implementation plan with AC traceability, allowed files, checks, stop conditions and rollback notes, plus self-contained task prompts. Use after spec approval and before any edit.
user-invocable: false
---

# agk-plan (book Ch.07)

Templates:
- `templates/sdlc/planning-input-package.md`
- `templates/sdlc/plan.md`
- `templates/sdlc/plan-review-rubric.md`
- `templates/sdlc/task-prompt.md`

Rules: P-2, P-14, P-21, P-30.

1. **Gate.** The spec is `Approved`. If it is not, STOP and route back to `agk-spec`.
2. Build the **planning input package**:
   - spec path and status, the relevant ACs
   - git state, target, allowed and disallowed files
   - non-goals, constraints, known risks
3. Ask the **missing-context question**. If an answer is missing, record it under Open questions or STOP.
4. Write the plan:
   - goal, assumptions, non-goals, files allowed and not allowed
   - small tasks: one coherent diff each, a vertical slice where possible
   - order and dependencies
   - an **AC traceability table**: every AC maps to a step and every step to an AC
   - checks that can fail
   - risks, **stop conditions**, rollback notes
5. **Planning never edits files** (P-2). If you notice an edit happened during planning, record a boundary violation and restart with a stricter instruction.
6. Self-review with the plan rubric: PASS or NEEDS REVISION. Then run `ai-gate request-approval T-NNN plan`. Only the **human** approves: `/agk-approve T-NNN plan`.
7. For each step, choose the executing role (W-1) and the minimum effort. Write NEXT PROMPT (≤10 lines, self-contained) following the task-prompt template.
   - Name the role in the plan step itself, for example `8. (terra) …`, `10a. (luna) …`.
   - If a step mixes judgment work and mechanical work, split it into sub-steps with separate roles.
   - luna: gate and regression runs, boundary checks, check reports and NOT CHECKED records, one-sentence fixes (LOW review findings, test hygiene), docs that transcribe recorded evidence.
   - terra: new logic, harness or design work, probes whose result needs interpretation, docs that state risks.
   - `Risk: high` does not move work from luna to terra; it makes `reviewer` mandatory for the review.
