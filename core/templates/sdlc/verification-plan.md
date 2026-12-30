<!-- Source: AI Software Engineering (book), book.txt lines 9709-9738,9743-9785. Verbatim except book examples -> <placeholders> -->
# TEMPLATE: Verification plan + AC-to-check matrix

<!-- L9709-9738 -->
Template:

Change/task:
Acceptance criteria:
Manual checks:
Existing automated checks:
AI evaluation prompt:
Evidence to record:
Stop conditions:
Decision rule:

Rule:
Verification plan must be proportional to change size.

For a docs-only README change, a proportional plan may be:
manual README inspection;
git diff --name-only;
git diff;
optional Markdown preview if available;
bounded AI evaluation against AC1–AC6.

It should not be:
install test framework;
create browser automation;
add CI pipeline;
build evaluation platform;
ask AI to rewrite the implementation.

<!-- L9743-9785 -->
7. Deriving checks from acceptance criteria
Checks should come from acceptance criteria.

For <TASK-ID>:
AC1 Todo is explained.
AC2 Doing is explained.
AC3 Done is explained.
AC4 Prototype-only limitation is explicit.
AC5 No external links.
AC6 No other files changed.

This gives a simple check matrix:

Acceptance criterion           Check                             Evidence
Todo is explained              manual README                     pass/fail note
                               inspection
Doing is explained             manual README                     pass/fail note
                               inspection
Done is explained              manual README                     pass/fail note
                               inspection
Prototype-only limitation      manual README                     pass/fail note
explicit                       inspection
No external links              diff/README inspection            pass/fail note
No other files changed         git diff --name-only              changed-files output

No acceptance criterion should be accepted only because AI says it is satisfied.

A good check has a failure condition.

Example:
Check:
README contains explanation of Todo.

Pass:
Todo is described as a task not started yet.

Fail:
Todo is listed but not explained.

Unclear:
Todo is mentioned, but explanation is ambiguous.
