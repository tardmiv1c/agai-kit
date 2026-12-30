---
name: agk-workflow-control-plane
description: Design a deterministic multi-agent workflow control plane (run state, step contracts, retry/timeout/idempotency, trust and permission boundaries, approval and evidence map, failure/stop register). Use when automating agent pipelines in CI or services, not for single tasks.
user-invocable: false
---

# agk-workflow-control-plane (book Ch.13 §17, Lab 13B)

Template: `templates/sdlc/workflow-control-plane.md`. Rules: P-38, P-46.

1. Use deterministic code for known routing and policy. Use an agent only for bounded judgement.
2. Each run has a run_id, status, step, owner, I/O refs and approval state.
3. Each step contract has: input refs, trust classification, requested action, allowed tools, output schema, evidence refs, stop conditions.
4. Retry only for idempotent steps under an explicit policy. An irreversible action requires STOP and a human decision.
5. Draw the five boundaries: untrusted input, agent runtime, worker/sandbox, credentials, human approval.
6. CI is a deterministic verifier. Its result is not human approval.
