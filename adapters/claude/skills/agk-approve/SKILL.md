---
name: agk-approve
description: "Approve what waits for you: a stage or a task's spec, plan or review. Only a human can run it."
argument-hint: "[S1 | T-003]"
disable-model-invocation: true
---

A hook has already run this command. Its output is in your context as "ai-gate result".
If there is no such result, tell the user that nothing was recorded because the agai-kit hook did not run
(check `/hooks`, then run `agai-kit update`), and stop. Never run the command yourself.

Tell the user in one line what was approved. Then continue with skill `agk-drive`.
