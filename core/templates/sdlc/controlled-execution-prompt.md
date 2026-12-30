<!-- Source: AI Software Engineering (book), book.txt lines 8657-8701. Verbatim except book examples -> <placeholders> -->
# TEMPLATE: Controlled execution prompt

<!-- L8657-8701 -->
Prompt pattern:
Execute only this task.

Approved spec:
...

Approved implementation plan:
...

Task ID:
...

Goal:
...

Allowed files:
...

Disallowed files:
...

Acceptance criteria covered:
...

Constraints:
- do not change disallowed files;
- do not install dependencies;
- do not commit;
- do not rewrite unrelated content;
- stop if scope is unclear;
- stop if diff becomes too large to review comfortably.

After editing:
- summarize changed files;
- show git diff;
- show checks/evidence requested;
- do not claim completion without evidence.

Expected AI behavior:
make bounded edit;
show changed files;
show diff;
show checks/evidence;
do not commit;
do not expand scope.
