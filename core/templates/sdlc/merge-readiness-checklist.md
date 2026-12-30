<!-- Source: AI Software Engineering (book), book.txt lines 11765-11844. Verbatim except book examples -> <placeholders> -->
# TEMPLATE: Merge readiness checklist + review outcomes

<!-- L11765-11844 -->
8. Merge readiness checklist
Before asking for review, check:
[ ] Spec is Approved.
[ ] Plan is Approved.
[ ] Final changed files are known.
[ ] Final diff is reviewed.
[ ] Chapter 08 evidence package exists.
[ ] Chapter 09 check report exists.
[ ] Chapter 10 revision section exists or “No revision required” is recorded.
[ ] Regression checks are recorded if revision happened.
[ ] No fake checks are present.
[ ] AI summaries were compared to actual evidence.
[ ] Known risks are listed.
[ ] Non-goals are listed.
[ ] Review packet is created.
[ ] Review packet did not change implementation files.

Rule:
Review preparation should only create or update review documentation.
It should not modify the implementation.

If implementation changes during review preparation:
stop;
return to Chapter 08 or Chapter 10 depending on reason;
do not pretend it is only documentation.

The cleanest review preparation change should affect only:
review-packets/<task-id>-review-packet.md

or equivalent review documentation.

It should not change:
prototypes/<name>/README.md;
source files;
tests;
dependencies;
spec;
implementation plan.

If those files change, you are no longer only preparing review.

9. Review outcomes
Human review can produce:

APPROVE;
REQUEST CHANGES;
REJECT;
RETURN TO PLANNING.

Decision table:

Review outcome                    Meaning                         Next step
APPROVE                           ready to merge                  record decision
REQUEST CHANGES                   bounded change needed           return to Chapter 10
REJECT                            change should not merge         record reason
RETURN TO PLANNING                scope/spec/plan issue           return to Chapter 06/07

Rule:
REQUEST CHANGES is not permission for broad implementation.

If reviewer requests a small wording fix:
return to Chapter 10;
create bounded revision prompt;
review revision diff;
run regression checks;
update check report;
return to review.

If reviewer requests a new feature:
record as follow-up;
return to Chapter 06/07 if it should be pursued.

If reviewer rejects the change:
record reason;
do not merge;
decide whether to rollback, rewrite, or abandon.
