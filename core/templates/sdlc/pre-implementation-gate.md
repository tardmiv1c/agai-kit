<!-- Source: AI Software Engineering (book), book.txt lines 8576-8604. Verbatim except book examples -> <placeholders> -->
# TEMPLATE: Pre-implementation gate

<!-- L8576-8604 -->
8. Pre-implementation gate
Before allowing AI to edit files, check the gate.
[ ] Approved spec exists.
[ ] Spec status is Approved.

[ ] Approved implementation plan exists.
[ ] Implementation plan status is Approved.
[ ] Task prompt is ready.
[ ] Task is small.
[ ] Allowed files are explicit.
[ ] Disallowed files are explicit.
[ ] Stop conditions are explicit.
[ ] Current git status is known.
[ ] There are no unrelated uncommitted changes, or they are intentionally protected.
[ ] Expected checks/evidence are known.

If any item fails:
do not implement;
return to planning or context gathering.

Approval stop rule:
If spec status is not Approved, stop and return to Chapter 06.
If implementation plan status is not Approved, stop and return to Chapter 07.

A failed gate is not failure.

It is prevention.
