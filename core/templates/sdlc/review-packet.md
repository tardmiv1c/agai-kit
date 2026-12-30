<!-- Source: AI Software Engineering (book), book.txt lines 11880-11967,11722-11758. Verbatim except book examples -> <placeholders> -->
# TEMPLATE: Review Packet + reviewer instructions

<!-- L11880-11967 -->
11. Review packet template
Use this template for Lab 11:
# Review Packet — <TASK-ID> <Change title>

Status: Draft / Ready for review / Approved / Changes requested / Rejected

## Task

Task ID:
Intent:
Related spec:
Related plan:

## Final changed files

...

## Final diff summary

...

## Acceptance criteria

...

## Evidence summary

Chapter 08 evidence package:
Chapter 09 check report:
Chapter 10 revision/regression section:

## Checks status

Manual checks:
Existing automated checks:
AI evaluation:
Regression checks:

## Known risks and limitations

...

## Non-goals

...

## AI summary verification

AI summary used? yes/no
Compared against actual diff? yes/no
Unsupported AI claims:

## Reviewer instructions

Please focus on:
...

Please do not expand review into:
...

## Requested decision

APPROVE / REQUEST CHANGES / REJECT / RETURN TO PLANNING

## Reviewer decision

Decision:
Reason:
Evidence used:
Follow-up:

A review packet status should not hide the decision.

For example:
Ready for review:
packet is ready for reviewer.

Approved:
human reviewer approved.

Changes requested:
human reviewer requested bounded changes.

Rejected:
human reviewer rejected the change.

<!-- L11722-11758 -->
For <TASK-ID>:
Please review this small change for <TASK-ID>.

Focus on:
- whether README explains Todo, Doing and Done clearly;
- whether prototype-only limitation is still explicit;
- whether no new statuses were added;
- whether no external links were added;
- whether only allowed file changed;
- whether regression checks after revision are acceptable.

Do not review:
- UI design;
- future status workflow;
- source-code architecture;
- installation guide;
- deployment.

This protects scope.

Reviewer can still raise serious concerns.

But new ideas should be handled as follow-up.

They should not be hidden inside this merge.

Example:
Reviewer comment:
Maybe add Blocked status.

Classification:
new scope.

Route:
Chapter 06/07 follow-up, not this merge.
