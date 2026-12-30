# Release {milestone}

<!-- Stage S6. Gate values: PASS / FAIL / BLOCKED / NOT APPLICABLE (reason) / NOT CHECKED. NOT CHECKED is never PASS.
     The human decision is recorded with: /agk-approve S6 -->

Review verdict: PENDING

## Scope
Milestone: {milestone}
Tasks: TODO

## Build
<!-- Evidence counts only for exactly this build. Artifacts: "- <name> sha256:<64 hex>", or "- NOT APPLICABLE: <reason>". -->
Commit: TODO
Artifacts:
- TODO

## Evidence levels
<!-- Levels and the required ones come from agai.toml [evidence]. A lower level never proves a higher one.
     A PASS names the build: at least 12 characters of the commit or of an artifact sha256. -->
| Level | Status | Evidence |
|---|---|---|
| source | TODO | tests and checks on the commit |
| package | TODO | the built artifact, checked outside the source tree |
| installed | TODO | the same artifact running in the target or staging environment |
| field | TODO | real users, devices or traffic |

## Not proven
TODO: every level above that is not PASS, and what that leaves open.

## Gates
| Gate | Status | Evidence |
|---|---|---|
| Acceptance (all tasks done) | TODO | |
| Regression | TODO | |
| Security | TODO | |
| Rollback understood | TODO | |
| Known risks reviewed | TODO | |

## Environment
TODO: target, config, migrations, secrets handled (no values).

## Observability
TODO: how we know it is healthy.

## Rollback
TODO: method, owner, post-rollback checks.

## Known risks
TODO

## Release notes
TODO: what, why, user impact, ops impact, limitations.

## Decision
Recommended: TODO (RELEASE / HOLD / RETURN TO REVIEW / RETURN TO PLANNING)
