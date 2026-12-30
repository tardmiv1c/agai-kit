<!-- Source: AI Software Engineering (book), book.txt lines 9864-9888,10244-10253. Verbatim except book examples -> <placeholders> -->
# TEMPLATE: AI evaluation prompt + review checklist

<!-- L9864-9888 -->
AI evaluation prompt:
Review this diff against the acceptance criteria only.

Rules:
- do not edit files;
- evaluate only the supplied evidence;
- do not suggest new scope;
- do not rewrite the implementation;
- do not create new acceptance criteria;
- do not invent files or commands;
- mark each acceptance criterion PASS / FAIL / UNCLEAR;
- list scope violations if any;
- compare AI implementation summary against actual diff;
- identify missing evidence;
- frame any implementation change as REVISE / REJECT follow-up, not as immediate work;
- do not make final acceptance decision.

Expected AI evaluation output:
criterion-by-criterion review;
scope violation list;
missing evidence list;
risk notes;
recommendation to accept/revise/reject, but not final decision.

Final decision remains human.

<!-- L10244-10253 -->
Step 8. Review AI evaluation
Check:
[ ] AI did not invent files.
[ ] AI did not claim commands were run without output.
[ ] AI did not add new requirements.
[ ] AI did not turn evaluation into implementation.
[ ] AI marked unclear items as UNCLEAR, not PASS.
[ ] AI recommendation is supported by actual evidence.

Unsupported AI claims must be recorded.
