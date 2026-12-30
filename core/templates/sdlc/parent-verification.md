<!-- Source: AI Software Engineering (book), book.txt lines 13745-13759,14105-14110. Verbatim except book examples -> <placeholders> -->
# TEMPLATE: Parent verification record + checklist

<!-- L13745-13759 -->
  •        whether the output matches the subgoal;
  •        whether evidence exists;
  •        whether the scope changed;
  •        whether hidden tool use occurred;
  •        whether unsupported claims appeared;
  •        whether the conclusion can be reproduced;
  •        whether it conflicts with other findings.

8.9. Step 9 — Conflict handling
If two subagents disagree:
do not choose an answer based on model confidence;
compare the evidence;
check the source of truth;
run a targeted check;
escalate to a human.

<!-- L14105-14110 -->
The parent agent should record separately:
Subagent claim;
Evidence checked;
Result confirmed / not confirmed;
Conflict;
Human decision.
