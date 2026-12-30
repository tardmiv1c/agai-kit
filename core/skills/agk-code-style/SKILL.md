---
name: agk-code-style
description: Apply the project's code style (FCIS manifesto + the language profile named in PROJECT.md) when writing or reviewing code, and run its linter. Use for any code change or code review in the project.
user-invocable: false
---

# agk-code-style (FCIS)

1. Read `PROJECT.md` → `Style:` to find the profile, e.g. `styles/fcis/languages/python/STYLE.md`. Read only the profile, plus `styles/fcis/MANIFESTO.md` when a principle is unclear.
2. Apply the rules **in the core packages** listed in PROJECT.md. In the shell, relax them as `MANIFESTO.md` → "Where the principles apply" allows.
3. If a rule is marked ❌ or ⚠️ for the language, use the profile's **substitute**. Never port another language's idiom (FC-00).
4. Run the linter named in the profile. Python: `python3 .agai-kit/styles/fcis/languages/python/fcis_lint.py <paths>`. Record the exact output in the task's Validation section.
5. In a review, cite the violated rule as `FC-xx` with file:line. Suppressions (`fcis: ignore[...]`) need a reason, and the reviewer audits them.
6. A rule that hurts a specific case is **not** silently ignored. Propose a profile change as a follow-up (an ADR if it changes the architecture).
