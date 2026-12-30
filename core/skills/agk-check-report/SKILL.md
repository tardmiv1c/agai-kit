---
name: agk-check-report
description: Verify a change against its acceptance criteria - verification plan, AC-to-check matrix, run existing checks, optional bounded AI evaluation, and write the check report with PASS/FAIL/UNCLEAR/NOT CHECKED. Use in the review phase before any accept decision.
user-invocable: false
---

# agk-check-report (book Ch.09)

Templates:
- `templates/sdlc/verification-plan.md`
- `templates/sdlc/check-report.md`
- `templates/sdlc/ai-eval-prompt.md`

Rules: P-3 … P-9.

1. **Entry gate.** An evidence package exists. If it does not, route back to implementation.
2. **Verification plan.** For each AC, choose the lightest check that can **fail**: an existing test, lint, type check, or a manual step with expected output.
3. Use **existing** checks only. Do not add frameworks or dependencies. Add a test only if the spec requires it.
4. Run the checks. Record the exact command, exit code and the relevant output. Never paraphrase a result you did not see (P-5).
5. Mark each AC `PASS` / `FAIL` / `UNCLEAR` / `NOT CHECKED`. UNCLEAR is not PASS.
   Record the evidence level reached (`source`, `package`, `installed`, `field`) and what stays **not proven**. A simulator is not `field`.
6. **Optional AI evaluation.** A read-only reviewer gets the spec, diff and check output, and returns findings with evidence. Review that evaluation too: hallucinated files, assumed checks, new requirements, over-approval (P-9).
7. Record any **unsupported claims** from the implementer.
8. Decision recommendation: ACCEPT (all ACs PASS, with evidence), REVISE (see `agk-revision`), REJECT or RETURN TO PLANNING. The human decides.
