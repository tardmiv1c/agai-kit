<!-- Source: AI Software Engineering (book), book.txt lines 12781-12862,12619-12632,12539-12566. Verbatim except book examples -> <placeholders> -->
# TEMPLATE: Release Checklist, decision table, release notes

<!-- L12781-12862 -->
15. Release checklist template
# Release Checklist — <CHANGE_ID>

Status: Draft / Ready / Released / Held / Superseded

## Change summary

Change ID:
Intent:
Related spec:
Related plan:
Related review packet:

## Review evidence

Human review decision:
Reviewer:
Date:
Open review concerns:

## Checks and gates

| Gate | Status | Evidence |
|---|---|---|
| Acceptance checks recorded | PASS/FAIL/BLOCKED/NOT APPLICABLE/NOT CHECKED | ... |
| Regression checks recorded | PASS/FAIL/BLOCKED/NOT APPLICABLE/NOT CHECKED | ... |
| Security gate | PASS/FAIL/BLOCKED/NOT APPLICABLE/NOT CHECKED | ... |
| Known risks documented | PASS/FAIL/BLOCKED/NOT APPLICABLE/NOT CHECKED | ... |
| Rollback understood | PASS/FAIL/BLOCKED/NOT APPLICABLE/NOT CHECKED | ... |

## Environment readiness

Target environment:
Config changes:
Secrets needed:
Data migration needed:
Environment-specific risks:

## Observability readiness

Logs:
Metrics:
Traces:
Error visibility:
How will we know the release is healthy?

## Rollback readiness

Rollback method:
Human approval required:
Rollback owner:
Post-rollback checks:

## Known risks and limitations

...

## Release notes

What changed:
User-visible impact:
Operational impact:
Known limitation:

## Feedback plan

Feedback sources:
How feedback becomes spec/test/checklist:
Owner:

## Release decision

Decision:
RELEASE / HOLD / RETURN TO REVIEW / RETURN TO PLANNING

Reason:
Evidence used:
Follow-up:


<!-- L12619-12632 -->
Decision table:

Condition                                    Decision
Review approved and release checklist        RELEASE
passes
Evidence incomplete but task still valid     HOLD
Reviewer decision missing or unclear         RETURN TO REVIEW
New requirement or risk changes scope        RETURN TO PLANNING

Condition                                     Decision
Security gate missing for production change   HOLD or RETURN TO PLANNING
Rollback not understood                       HOLD

<!-- L12539-12566 -->
Release notes should be short:
What changed?
Why?
User-visible impact?
Operational impact?
Rollback note?
Known limitations?

For <TASK-ID>:
What changed:
README now explains Todo, Doing and Done for the prototype.

Why:
make prototype task status semantics clearer.

User-visible impact:
readers understand the change better.

Operational impact:
none expected.

Rollback:
revert README wording.

Known limitation:
prototype-only documentation.

Release notes are operational memory, not marketing.
