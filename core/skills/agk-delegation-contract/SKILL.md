---
name: agk-delegation-contract
description: Delegate a bounded subgoal to a subagent with an explicit contract (inputs, excluded inputs, permission boundary, required output and evidence, stop conditions) and verify the returned result as the parent. Use before spawning any subagent outside the standard run-task roles, or for parallel/independent review.
user-invocable: false
---

# agk-delegation-contract (book Ch.13 §8–14)

Templates: `templates/sdlc/delegation-contract.md` and `templates/sdlc/parent-verification.md`. Rules: P-40 … P-46.

1. **Decide whether to delegate at all.** Delegate when you need separate expertise, independent review, isolated context or safe parallel work. Do not delegate when the task is small, the boundary is unclear, or the output cannot be verified.
2. Write the contract:
   - parent goal and delegated goal (verifiable)
   - allowed inputs, **excluded inputs**, source of truth
   - tools, and the permission boundary: read, write, network, credentials, further delegation (default **none**)
   - required output and required evidence
   - stop conditions, human approval points
3. Required output: result, evidence, files inspected, tools used, assumptions, uncertainty, findings, stop triggered, next route.
4. **Parent verification:**
   - Does the output match the subgoal?
   - Is the evidence real?
   - Did the scope change, or did hidden tool use happen?
   - Can the result be reproduced?
   - Does it conflict with other outputs?

   Result: ACCEPT, REVISE, REJECT or STOP.
5. Conflicts are settled by evidence, the source of truth and a targeted check, then by the human. Never by confidence (P-44).
6. One writer per file. Parallel agents are not independent verification if they share an assumption.
