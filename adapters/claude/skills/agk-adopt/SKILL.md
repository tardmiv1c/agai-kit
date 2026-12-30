---
name: agk-adopt
description: "Accept agai.toml for a project that already has code. Only a human can run it."
argument-hint: "<reason>"
disable-model-invocation: true
---

A hook has already run this command. Its output is in your context as "ai-gate result".
If there is no such result, tell the user that nothing was recorded because the agai-kit hook did not run
(check `/hooks`, then run `agai-kit update`), and stop. Never run the command yourself.

Tell the user in one line what was adopted, and which files may now change without a task. Then continue with skill `agk-drive`.
