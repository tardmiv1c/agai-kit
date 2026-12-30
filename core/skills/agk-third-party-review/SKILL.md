---
name: agk-third-party-review
description: Review a third-party skill, plugin, MCP server, agent definition, prompt collection or package before use - provenance, permissions, network, writes, credentials, prompt injection, hidden delegation, pinning - and record ACCEPT/REVISE/REJECT for a pinned version. Use before installing or copying any external AI resource.
user-invocable: false
---

# agk-third-party-review (book Ch.13 §16, Appendix E)

Template: `templates/sdlc/third-party-review.md`. Rules: P-25, P-48, P-50.

1. Read the **entire** resource before running it. Do not run it before that.
2. Record: name, category, URL, owner, license, **pinned version or commit**, review date.
3. Check:
   - permissions requested
   - network destinations
   - filesystem writes
   - destructive commands
   - dependencies
   - credentials
   - **prompt-injection** text, e.g. "ignore previous instructions"
   - hidden delegation
   - model or version assumptions
4. Trial run in a sandbox: a disposable repo, fake data, no production credentials, restricted network. A sandbox reduces impact; it does not prove safety.
5. Recommend ACCEPT, REVISE or REJECT. ACCEPT covers **only the reviewed pinned version**. Installing it is a **human decision**.
6. Re-review triggers: a version bump, a permission change, a new network destination, or an ownership change.
