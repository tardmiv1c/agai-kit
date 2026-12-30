<!-- Source: AI Software Engineering (book), book.txt lines 2881-2919,3331-3438. Verbatim except book examples -> <placeholders> -->
# TEMPLATE: Controlled prototype prompt + record

<!-- L2881-2919 -->
Full prompt for Lab 3:
Create a simple <project> prototype for learning only.

Goal:
- show at least one project;
- show at least three tasks inside a project;
- show visible task statuses;
- allow adding a task in a simple demo way;
- include a clear note that this demo is not saved to a real database.

Boundaries:
- this is not production-ready;
- do not use real secrets;
- do not use production data;
- do not use external paid services;
- do not connect to a real database;
- do not install dependencies by default;
- do not use external scripts, CDNs, remote fonts or remote assets by default;
- put all files under prototypes/<name>/;
- do not modify AGENTS.md or project config;
- if you suggest commands, classify their risk first.

Output:
- files for a simple static prototype or Markdown mockup;
- assumptions;

- known limitations;
- production risks.

You do not need to use a long prompt every time. The important part is to understand its structure:

Part                                           Purpose
learning only                                  not production
Goal                                           what we want to see
Boundaries                                     what must not happen
Output                                         which artifacts we need
Risks                                          what must be recorded

<!-- L3331-3438 -->
# Lab 03 — Controlled Vibe Coding

## Starting Git State

clean / not clean

## Execution Mode

Chat mode / Coding-agent mode

## Prototype Boundary

Allowed folder:
Disallowed files:

## Plan Before Code

Assumptions:
Intended files:
Commands:
Limitations:
Risks:

## Prompt Used

...

## AI Output Summary

What did AI generate?

## Changed Files

...

## Diff Review

Were changes in scope?
Any unrelated files?
Any AGENTS.md/config changes?

## Command Risk Review

Did AI suggest commands?
How were they classified?

## Secret Check

Any secret-shaped values?

## Dependency Check

Any dependency installation suggested?
Any external scripts/CDNs/remote fonts/remote assets included?

## Production Risk List

- ...
- ...
- ...
- ...
- ...

## Useful Ideas

- ...

## Not Production-Ready Because

- ...

## Decision

Discard / keep as reference / convert to spec later / implement properly later

## Cleanup / Containment Action

What did you do with prototype files?

## Conclusion

This prototype helped because...
It must not be shipped because...

Minimum acceptable Lab 3 result
[ ] git status checked before generation;
[ ] dirty Git state handled or recorded;
[ ] execution mode selected;
[ ] prototype boundary defined;
[ ] AI plan requested before code;
[ ] controlled prompt used;
[ ] AI output kept inside allowed folder or violation recorded;
[ ] git status checked after generation;
[ ] git diff reviewed;
[ ] AGENTS.md/config violation check completed;
[ ] secret check completed;
[ ] dependency / remote asset check completed;
[ ] command risk reviewed;
[ ] at least 5 production risks listed;
[ ] decision recorded: discard / keep as reference / convert to spec / implement properly later;
[ ] cleanup / containment action recorded.
