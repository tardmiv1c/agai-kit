---
name: agk-review-packet
description: Prepare a review packet (change, evidence, risks, non-goals, reviewer instructions, requested decision) and run the merge-readiness checklist; as reviewer role return PASS/BLOCK with file:line evidence. Use at the end of the review phase.
user-invocable: false
---

# agk-review-packet (book Ch.11)

Templates: `templates/sdlc/review-packet.md` and `templates/sdlc/merge-readiness-checklist.md`. Rules: P-3, P-7, P-18, P-50.

## As the drafter (sol/luna)
1. Gate: a check report exists, and the revisions are closed or recorded.
2. Fill in the packet: task, final changed files, diff summary, ACs with results, evidence summary, checks, **risks**, non-goals, a comparison of the AI summary against the diff, **reviewer instructions** (what to focus on, what not to review), and the requested decision.
3. Never invent checks or approvals, never hide failures, never erase risks. Touch no implementation file (P-18).

## As the reviewer (reviewer role, read-only)
1. Read the task, the Approved spec, `git diff` and the check report. Look at the knowledge graph only **after** you have formed your view from the diff.
2. A finding is valid only with **file:line, evidence and a violated rule** (spec section, P-xx or FC-xx). No evidence means no finding (P-7).
3. Output `PASS` or `BLOCK`, followed by the findings, sorted by severity.
4. You never approve the merge. The human chooses APPROVE (`/agk-approve T-NNN review`), REQUEST CHANGES, REJECT or RETURN TO PLANNING.
