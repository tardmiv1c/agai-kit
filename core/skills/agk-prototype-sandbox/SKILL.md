---
name: agk-prototype-sandbox
description: Run controlled vibe coding - a throwaway prototype in an isolated folder with no secrets, no dependency installs, plan-before-code, diff inspection and a risk list, ending in an explicit discard/reference/spec decision. Use when the user wants a quick prototype or spike, not production code.
user-invocable: false
---

# agk-prototype-sandbox (book Ch.03)

Templates: `templates/sdlc/prototype-record.md` and `templates/sdlc/production-risk-list.md`.

1. Check git state (`agk-git-state-check`). If it is dirty, STOP.
2. Boundary: write only to `prototypes/<name>/`. AGENTS.md, `.env`, config, `src/`, `tests/` and `specs/` are off limits.
3. Plan before code: assumptions, intended files, commands, limitations, risks.
4. No dependency installs and no remote assets or CDNs (P-34). No real data or secrets.
5. Afterwards, inspect `git status` and `git diff`. A change outside the boundary is a violation.
6. Write a risk list with at least 5 risks.
7. The human decides: **discard**, keep as a reference, or convert to a spec and implement properly through `agk-new-task`.
8. A prototype is guilty until promoted. Never merge it as production code.
