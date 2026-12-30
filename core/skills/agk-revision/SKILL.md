---
name: agk-revision
description: Handle a failed check or review concern as a bounded revision (max 2) with classification, single-issue revision prompt, regression check, or rollback record. Use when a check FAILs or a reviewer requests changes.
user-invocable: false
---

# agk-revision (book Ch.10)

Templates: `templates/sdlc/revision.md` and `templates/sdlc/rollback-record.md`. Rules: P-15 … P-17, P-38, P-50.

1. **Classify:** BUG / SPEC GAP / SCOPE CHANGE / CHECK GAP / REVIEW CONCERN.
   - SPEC GAP or SCOPE CHANGE, or anything that needs a new AC: **not a revision**. RETURN TO PLANNING (sol).
   - CHECK GAP: route to `agk-check-report`.
2. The revision must fit in **one sentence**, with one issue and the allowed files only.
3. Count the revisions in the task. If this would be the **3rd**, STOP and RETURN TO PLANNING (P-16).
4. Set the task Status back to `implementing`; the edit hook only allows code edits for tasks in `implementing`. Write the bounded revision prompt as NEXT PROMPT (role per W-1, usually luna or terra). An earlier `review` approval is void anyway, because Implementation/Review changed.
5. After the fix:
   - review the revision diff
   - **regression check**: re-run the checks for every AC that previously passed (P-17)
   - append a "Revision N" record
6. **Rollback:** propose it only. A destructive restore or revert needs explicit human approval. Fill in the rollback record (P-50).
