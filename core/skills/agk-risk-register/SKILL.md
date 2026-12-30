---
name: agk-risk-register
description: Maintain a project risk register (risk, area, severity, evidence, owner, status OPEN/MITIGATED/ACCEPTED). Use when a review, plan or release surfaces a risk that outlives the current task.
user-invocable: false
---

# agk-risk-register (book Appendix A)

Template: `templates/sdlc/risk-register.md`. Keep it in `docs/RISKS.md`.

1. Each row has: risk, area, severity, evidence (a link), owner, status.
2. ACCEPTED requires a human decision, recorded with the name and date (P-50).
3. Link each risk to the tasks or ADRs that mitigate it. Review the register at every release.
