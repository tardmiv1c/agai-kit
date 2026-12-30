---
name: agk-release-readiness
description: Prepare a release checklist (gates, environment, observability, rollback, security honesty, risks, release notes, feedback plan) and a RELEASE/HOLD recommendation. Use in the publishing phase before any commit/tag/push/deploy.
user-invocable: false
---

# agk-release-readiness (book Ch.12)

Document: `docs/releases/<milestone>.md` (stage S6, created by `ai-gate start S6`). Full template: `templates/sdlc/release-checklist.md`. Rules: P-6, P-8, P-18, P-19, P-50.

1. **Inputs.** The review packet and the human review decision. If either is missing, route back: missing review goes to review-packet, missing evidence to check-report, missing revision evidence to revision.
2. Release preparation **adds no implementation** (P-18). If a change turns out to be needed, route it to revision or planning.
3. **Build and evidence levels.** Record the full commit and the sha256 of every artifact. Fill in one row per evidence level; each PASS names this build. Evidence from another build is NOT CHECKED. List everything that is not PASS under `## Not proven`. `ai-gate` checks all of this.
   Then fill in every gate: acceptance, regression, **security**, risks, rollback. Each gets `PASS/FAIL/BLOCKED/NOT APPLICABLE(reason)/NOT CHECKED`. A security check that was not done is NOT CHECKED and blocks production.
4. Environment: target, config, secrets handled without values, migrations.
5. Observability: logs, metrics, error visibility, and "how do we know it is healthy".
6. Rollback: method, owner, post-rollback checks. If rollback is not understood, the recommendation is HOLD.
7. Release notes: what, why, user impact, ops impact, rollback, limitations. Operational memory, not marketing.
8. Recommend `RELEASE` / `HOLD` / `RETURN TO REVIEW` / `RETURN TO PLANNING`. The **human decides**: RELEASE = `/agk-approve S6`. Commit, tag and push happen only after that decision, and never with `git add .` (P-32).
