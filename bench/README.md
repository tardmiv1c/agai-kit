# bench: the reference point for deciding whether to adopt agai-kit

The book rules out benchmarks (L9647, L10469). This is a deliberate kit addition, so the adoption decision rests on measurements.

## Design: 2×2 (same model, same requests, same budget in every cell)
| | baseline style (`styles/baseline-python.md`) | FCIS (manifesto + language profile) |
|---|---|---|
| bare agent (request + style only) | **A0: reference point** | A1: style effect |
| agai-kit (protocol, roles, gates, skills) | A2: process effect | **A3: full approach** |

- A1 − A0 = the effect of the style.
- A2 − A0 = the effect of the process.
- A3 shows whether the two effects add up.

## Run
```sh
python3 bench/run.py --suite taskflow --cells A0,A3 --tool reference --runs 1              # self-test, no LLM, free
python3 bench/run.py --suite taskflow --cells A0,A1,A2,A3 --tool claude --model sonnet --runs 3
python3 bench/run.py --suite taskflow --cells A0,A1,A2,A3 --tool codex --model gpt-6.1-terra --runs 3
python3 bench/report.py bench/results/<stamp>
```
- **Cost:** one run is one agent session per request. The full grid of 4 cells × 3 requests × 3 runs is 36 sessions per model.
- **Pilot:** start with A0 vs A3, N = 3.
- **Kit cells:** human gates are passed by a proxy (`gates` column). This lowers fidelity compared with a real human review.

## Metrics (per run, JSON)
- **Correctness:** hidden acceptance tests, which the agent never sees.
- **Regressions:** earlier requests' hidden tests that are lost by the end.
- **Change cost:** lines changed in requests 2..n. This is the maintainability signal.
- **Static quality:** mypy --strict and ruff errors.
- **Style compliance:** fcis-lint errors. This only says whether a model *can* follow the standard; it is not a quality measure.
- **Process discipline:** scope violations (files outside the allowlist).
- **Cost and speed:** time and cost.

Not yet automated:
- mutation score (mutmut)
- the book's per-AC verdicts and unsupported-claim counts (read them from the task files)
- a blind review by 2–3 colleagues of anonymized diffs, scored 1–5 for readability and ease of change

## Statistics
- N ≥ 3 runs per cell. Report the median and the [min–max] spread.
- A difference counts only if it is larger than the spread within a cell.

## Adoption criteria (draft: the owner sets the thresholds)
- A3 is no worse than A0 on correctness, and its cost is at most +20%.
- A3 is better than A0 on change cost, regressions or blind review, beyond the spread.
- The result repeats on at least 2 models or tools.

## Choosing a suite
`suites/taskflow` is a **sample**. TaskFlow is the book's *learning* project for onboarding someone from zero, and it is used here only because its contract is small and style-neutral.
**Before the real adoption decision, build a suite from your own domain**, e.g. call routing rules, CDR rating, SIP dialog state, with the same layout:
```
suites/<name>/suite.toml      # name, language, core (pure package path)
suites/<name>/CONTRACT.md     # style-neutral public interface (plain values in/out)
suites/<name>/seed/           # starting repository
suites/<name>/tasks/NN-*.md   # chained requests; later ones change earlier code (change request, bug, refactor)
suites/<name>/hidden/         # conftest.py + test_NN_*.py, one file per request, using only CONTRACT.md
suites/<name>/reference/src/  # reference solution; must pass all hidden tests (self-test)
```
The planned requests 4–8 (change request, bug fix, cross-cutting refactor, time/ID logic, integration edge case) matter most, because they test maintainability. Add them to your own suite.
