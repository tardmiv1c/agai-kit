<!-- Source: AI Software Engineering (book), book.txt lines 6442-6463,6531-6570,6793-6802. Verbatim except book examples -> <placeholders> -->
# TEMPLATE: Spec review prompt, violation handling, self-review rubric

<!-- L6442-6463 -->
Prompt:
Review this spec before implementation.

Check:
1. unclear requirements;
2. missing acceptance criteria;
3. hidden scope expansion;
4. contradictions;
5. missing non-goals;
6. security or privacy concerns;
7. what context is needed before implementation.

Do not implement yet.
Do not edit files.

Expected AI output:
issues found;
missing context;
suggested spec clarifications;
no implementation;
no code;
no file edits.

<!-- L6531-6570 -->
15. Detecting spec violations
AI output violates the spec when it:
changes disallowed files;
adds behavior not in spec;
ignores non-goals;
adds dependencies;
adds external links;
claims production readiness;
fails acceptance criteria;
changes terminology;
uses stale context over approved spec.

Response:
stop;
quote spec section violated;
ask for revised plan;
do not accept change silently.

Example:

Spec says:
No UI implementation.

AI proposes:
Edit src/App.tsx and add a status dropdown.

Decision:
Reject plan as scope expansion.

Another example:
Spec says:
Statuses are Todo, Doing and Done.

AI proposes:
Add Blocked and Archived.

Decision:
Reject plan. New statuses require a separate spec update.

<!-- L6793-6802 -->
Rubric:
[ ] feature is specific;
[ ] status is Draft;
[ ] scope is clear;
[ ] non-goals are explicit;
[ ] acceptance criteria are testable;
[ ] examples reduce ambiguity;
[ ] no secrets or production data;
[ ] implementation is not requested yet;
[ ] spec can fit into AI context package.
