<!-- Source: AI Software Engineering (book), book.txt lines 8776-8792,8824-8851. Verbatim except book examples -> <placeholders> -->
# TEMPLATE: Diff review workflow + checklist

<!-- L8776-8792 -->
13. Diff review workflow
Recommended sequence:
1. Check git status before AI edit.
2. Run controlled task prompt.
3. Check git status after AI edit.
4. Inspect git diff --name-only.
5. Inspect git diff.
6. Compare diff to task prompt.
7. Compare diff to Approved spec.
8. Compare diff to acceptance criteria.
9. Run expected checks/evidence.
10. Build evidence package.
11. Decide: accept / revise / reject / rollback.

Key rule:
AI summary is not review.
Diff review is review.

<!-- L8824-8851 -->
15. Diff review checklist
Checklist:
[ ] Only allowed files changed.
[ ] No disallowed files changed.
[ ] Diff is small enough to review.
[ ] Diff matches task goal.
[ ] Diff does not add new requirements.
[ ] Diff respects non-goals.
[ ] Acceptance criteria covered by this task are satisfied.
[ ] No unrelated content was rewritten.
[ ] No external links/dependencies were added unless allowed.
[ ] Prototype/production boundary is preserved.
[ ] Expected checks/evidence were produced.
[ ] AI summary matches actual diff.

If any item fails:
do not accept yet.

Stop condition:
stop if diff is too large to review comfortably.

A large diff is a planning signal.

It may mean:
task is too broad;
AI expanded scope;
implementation should be split;
plan or prompt must be revised.
