---
name: agk-command-risk-classify
description: Classify a shell command by risk before running it (read-only, modifies-local, installs-deps, deletes-data, changes-system, contacts-external) and decide run / ask / refuse. Use before running any unfamiliar, destructive, network or install command.
user-invocable: false
---

# agk-command-risk-classify (book Ch.02)

Reference: `templates/sdlc/command-risk.md`. Rule: P-33.

| Class | Examples | Action |
|---|---|---|
| read-only | `ls`, `cat`, `git status/diff/log`, `graphify query` | run |
| modifies-local | edit files, `pytest` writing a cache, formatters | run only inside the allowed scope |
| installs-deps | `pip/uv/npm install`, `uv add` | **ask**; the task must allow it (P-34) |
| deletes-data | `rm`, `git clean`, `git reset --hard`, `DROP`, `DELETE` | **ask**; prefer a reversible alternative |
| changes-system | `sudo`, `systemctl`, editing configs outside the repo | **refuse** unless the human explicitly asks |
| contacts-external | `curl`, `git push`, API calls, `curl | sh` | **ask**; never pipe into a shell |

If you do not understand a command, do not run it. Explain it and ask.
