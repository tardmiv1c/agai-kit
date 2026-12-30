---
name: agk-help
description: "Help: what you can type, where the project is, and what waits for you."
disable-model-invocation: true
---

A hook has already run this command. Its output is in your context as "ai-gate result".
If there is no such result, tell the user that nothing was recorded because the agai-kit hook did not run
(check `/hooks`, then run `agai-kit update`), and stop. Never run the command yourself.

Using only that result, answer in the user's language and in plain words:
1. where the project is, in one sentence
2. what waits for them, with the exact command to type
3. the list of `/` commands, one short line each
4. what S and T mean, and the three approvals of a task (spec, plan, review), in two or three short lines

Leave out the terminal commands unless they ask. Do not start any work.
