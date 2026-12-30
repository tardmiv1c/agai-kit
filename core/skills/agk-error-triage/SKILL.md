---
name: agk-error-triage
description: Triage an error artifact (stack trace, failing test, log) without changing code - locate where it failed, likely cause, file to inspect, safe next step. Use when an error appears and before any fix.
user-invocable: false
---

# agk-error-triage (book Ch.02)

1. Do **not** change code yet.
2. From the artifact, report:
   - where it failed (file:line)
   - what the message says
   - the likely cause, labeled as a hypothesis
   - which file to inspect
   - the safe next step
3. Confirm with the cheapest read-only check: reproduce it, read the code, `graphify affected`.
4. Route the outcome: in-task, use `agk-revision`. A new problem goes to `agk-feedback-routing`, then `agk-new-task`.
