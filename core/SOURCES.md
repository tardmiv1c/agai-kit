# Sources and traceability

Line numbers refer to the text of the book *AI Software Engineering*, which is not published here.
`W-*` rules come from *Multi-model Codex CLI Workflow* (Protocol v1.0). `FC-*` rules come from the *Functional Core / Imperative Shell Manifesto for Python 3.12+* (see `styles/fcis/`).

| Rule | Source |
|---|---|
| W-1 roles/model selection | Protocol v1.0 "Model selection", "Reasoning effort" |
| W-2 repository state | Protocol v1.0 "Repository state", "Minimal context", "Task lifecycle" |
| W-3 state machine | Protocol v1.0 "Task state machine"; gate mapping: book Ch.12 L12315–12326 |
| W-4 handoff | Protocol v1.0 "Handoff", "Prompt requirements", "Required output", "Completion criteria" |
| P-1 | L1524–1526, L2382–2383, L8410–8412 |
| P-2 | L7068, L7143–7145, L7677–7691 |
| P-3 | L8414–8415, L8899, L10027 |
| P-4 | L9591, L9594, L9724 |
| P-5 | L1866–1874, L4055–4057, L9813, L9838, L10205 |
| P-6 | L10181, L10250, L12402–12410, L12482–12483, L12934 |
| P-7 | L13886–13889, L14076–14078, L14217–14223 |
| P-8 | L12521, L12907 |
| P-9 | L9661–9663, L9914–9916, L9947 |
| P-10 | L8816–8818, L8738–8762 |
| P-11 | L3791–3826, L7216, L8681–8687, L8828 |
| P-12 | L4000–4025 |
| P-13 | L3938–3944 |
| P-14 | L7312–7313 |
| P-15 | L10629–10633, L10720, L10758, L11827, L12165–12169 |
| P-16 | L10985–10989 |
| P-17 | L10911, L10948–10954 |
| P-18 | L11460–11461, L12232, L12302–12303 |
| P-19 | L12226, L12315–12329 |
| P-20 | L5188, L5756–5760 |
| P-21 | L6104–6134, L6229 |
| P-22 | L6076–6078, L6531–6570, L7257–7258 |
| P-23 | L6575–6602, L9048–9056 |
| P-24 | L4806–4824, L16161–16172 |
| P-25 | L4842–4850, L14498–14499, L14535–14536, L17877–17884 |
| P-26 | L4762–4792, L4951–4968, L5042–5059, L16253–16256 |
| P-27 | L4788, L5132 |
| P-28 | L5251–5276, L7424–7434 |
| P-29 | kit addition (graphify navigation); isolation follows L13389–13393, L13895–13918 |
| P-30 | L7587–7589, L6508–6519 |
| P-31 | L2771–2797, L8609–8627, L1478–1479 |
| P-32 | L4130–4165 |
| P-33 | L1576–1618, L2195–2201 |
| P-34 | L2924–2972 |
| P-35 | L2050, L2739, L3008–3031 |
| P-36 | L1647–1675, L4862–4891, L14519–14520 |
| P-37 | L1005–1007, L1814–1832, L14515–14516 |
| P-38 | L14502–14508 |
| P-39 | L13424–13435, L14037–14070 |
| P-40 | L13121–13124, L13811–13873 |
| P-41 | L13690–13708, L13959–13971 |
| P-42 | L14129–14139, L14161–14175 |
| P-43 | L13220–13236, L13745–13806 |
| P-44 | L13753–13759, L13806 |
| P-45 | L14152–14158, L13895–13918 |
| P-46 | L14467–14469, L14539–14558 |
| P-47 | L13593–13597, L14605–14611 |
| P-48 | L13612–13618, L14228–14451 |
| P-50 | L780–787, L6130–6134, L11851–11855, L12634–12638, L13762–13772 |
| P-51 | L12584–12590, L17183–17208 |

## Known issues in the source material
- In the book's Appendix A the templates are numbered "E.1–E.13", which clashes with Appendix E's own "E.1–E.15". The kit names templates by file and does not use those numbers.
- Ch.04 (L4397) refers to a Lab 4 template file that is not in the PDF. `templates/sdlc/task-prompt.md` together with `diff-review-checklist.md` cover its content.
- The book rules out benchmarks and eval platforms (L9647–9652, L10469–10472). `bench/` is a deliberate kit addition, used for the adoption decision.

## Kit additions (not from the sources above)
| Rule | Rationale |
|---|---|
| G-1 … G-7, `agai.toml`, `lifecycle.toml`, `ai-gate`, `agk-drive` | Project-level lifecycle (S0–S7) for any IT system, with tool-enforced human approvals. It extends the book's change-level gates (L780–787, L13762–13772) to project scope. "Guardrails must be backed by tools and permissions, not only prompt text" (L521–523). |
