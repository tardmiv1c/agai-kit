<!-- Source: AI Software Engineering (book), book.txt lines 10701-10731,10774-10839,10901-10908,10966-10976. Verbatim except book examples -> <placeholders> -->
# TEMPLATE: Iteration classification, bounded revision prompt, regression check, revision section

<!-- L10701-10731 -->
5. Decision classification
Use the Chapter 09 check report.

Classify each finding before asking for any revision.

Finding                           Likely decision                 Meaning
All required checks pass          ACCEPT                          change can be accepted
One small wording issue           REVISE                          bounded correction is
                                                                  enough
Requirement violated              REJECT                          change does not satisfy task
Wrong files changed               ROLLBACK or REJECT              unsafe or out-of-scope
                                                                  change
Evidence missing                  do not ACCEPT                   run/check evidence or revise
                                                                  process
New requirement                   return to Chapter 06/07         not a revision
discovered
Task too broad                    return to Chapter 07            split task

Rule:
Do not use REVISE for new scope.

A REVISE decision is valid only when the issue is:
specific;
small;
inside the approved task;
inside the allowed file boundary;
fixable without new acceptance criteria.

If any of these is false, stop.

The next step is probably REJECT, ROLLBACK, or RETURN TO PLANNING.

<!-- L10774-10839 -->
7. Bounded revision prompt
A safe revision prompt should include:
source of issue;
allowed file;
specific correction;
unchanged areas;
stop conditions;
expected evidence.

Generic template:
Revise only the previous change for task <TASK_ID>.

Issue from check report:
<ONE ISSUE>

Allowed file:
<FILE>

Do not change:
<UNCHANGED AREAS>

Rules:
- fix only the stated issue;
- do not add new scope;
- do not add new acceptance criteria;
- do not edit disallowed files;
- do not rewrite unrelated sections;
- do not commit;
- show changed files;
- show diff;
- summarize what changed.

For <TASK-ID>:
Revise only the previous README change for <TASK-ID>.

Issue from check report:
Doing explanation is unclear.

Allowed file:
prototypes/<name>/README.md

Do not change:
Todo explanation;
Done explanation;
prototype-only limitation;
any source files;
any tests;
dependencies.

Rules:
- fix only the Doing explanation;
- do not add new statuses;
- do not add external links;
- do not rewrite unrelated sections;
- do not commit;
- show changed files;
- show diff;
- summarize what changed.

The prompt should make the boundary difficult to miss.

A vague prompt creates vague output.

A bounded prompt creates reviewable output.

<!-- L10901-10908 -->
Regression check template:
Previously passing criteria:
Revision target:
Regression checks:
Results:
Regression found? yes/no
Evidence:
Decision:

<!-- L10966-10976 -->
## Revision 1

Reason for revision:
Decision source:
Revision prompt:
Changed files:
Diff reviewed:
Regression checks:
Unsupported AI claims:
Decision after revision:
Follow-up:
