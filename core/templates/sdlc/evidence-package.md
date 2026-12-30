<!-- Source: AI Software Engineering (book), book.txt lines 8884-8918,8980-8993,9082-9115. Verbatim except book examples -> <placeholders> -->
# TEMPLATE: Evidence package, acceptance record, implementation log

<!-- L8884-8918 -->
17. Post-implementation evidence package
After AI edit, collect the evidence package before making a decision.

Required package:
baseline git status summary;
changed files after edit;
git diff or diff summary;
checks/evidence output;
acceptance-criteria comparison;
boundary violation check;
AI summary vs actual diff comparison;
human decision;
follow-up or rollback note.

Core rule:
No decision without evidence package.

Why this matters:
AI summary is a claim.
Evidence package is the review basis.
Human decision uses the evidence package.

Evidence package is not a new spec.

It is a decision packet.

For Lab 8, paste the evidence package into the implementation result section of the existing plan file or implementation
log.

It answers:
What changed?
How do we know?
Did it match the approved task?
Do we accept it?
What remains open?

<!-- L8980-8993 -->
Minimal acceptance record:
Decision:
Reason:
Evidence reviewed:
Open follow-up:

Do not write:
Accepted because AI said it was complete.

Write:
Accepted because git diff shows only README changed,
AC1–AC6 are satisfied,
no external links were added,
and no boundary violation was found.

<!-- L9082-9115 -->
Implementation log fields:
Task ID:
Date:
Files changed:
Diff reviewed:
Checks/evidence:
Evidence package:
Decision:
Boundary violations:
Follow-up:

Example:
Task ID:
<TASK-ID>

Files changed:
prototypes/<name>/README.md

Diff reviewed:
yes

Checks/evidence:
git diff --name-only;
git diff;
manual README inspection.

Decision:
ACCEPT

Boundary violations:
none

Follow-up:
none
