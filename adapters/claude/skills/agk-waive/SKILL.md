---
name: agk-waive
description: "Let one stage or task gate through as a recorded exception. Only a human can run it."
argument-hint: "S3 <reason> | T-003 plan <reason>"
disable-model-invocation: true
---

A hook has already run this command. Its output is in your context as "ai-gate result".
If there is no such result, tell the user that nothing was recorded because the agai-kit hook did not run
(check `/hooks`, then run `agai-kit update`), and stop. Never run the command yourself.

Tell the user in one line what was waived. Then continue with skill `agk-drive`.
