#!/usr/bin/env python3
"""bench/report.py: summarize bench/results/<stamp>/*.json into a Markdown table (median [min-max] per cell).

    python3 bench/report.py bench/results/20261209-150000 [more dirs...]
"""

from __future__ import annotations

import json
import statistics
import sys
from collections import defaultdict
from collections.abc import Callable, Sequence
from pathlib import Path

type Run = dict[str, object]
type Metric = Callable[[Run], float | None]


def tasks(run: Run) -> list[dict[str, object]]:
    value = run["tasks"]
    assert isinstance(value, list)
    return value


def final_hidden_rate(run: Run) -> float | None:
    last = tasks(run)[-1]["hidden"]
    assert isinstance(last, dict)
    passed = sum(p for p, _ in last.values())
    total = sum(t for _, t in last.values())
    return 100.0 * passed / total if total else None


def regressions(run: Run) -> float | None:
    """Hidden tests of earlier requests that passed right after their request but fail at the end."""
    ts = tasks(run)
    final = ts[-1]["hidden"]
    assert isinstance(final, dict)
    lost = 0
    for i, t in enumerate(ts[:-1]):
        hidden = t["hidden"]
        assert isinstance(hidden, dict)
        name = list(hidden)[i]
        lost += max(0, hidden[name][0] - final[name][0])
    return float(lost)


def change_cost(run: Run) -> float | None:
    later = tasks(run)[1:]
    return float(sum(int(t["lines_added"]) + int(t["lines_removed"]) for t in later)) if later else None  # type: ignore[call-overload]


def last(key: str) -> Metric:
    return lambda run: float(tasks(run)[-1][key])  # type: ignore[arg-type]


def total(key: str) -> Metric:
    def f(run: Run) -> float | None:
        values = [t[key] for t in tasks(run)]
        return None if any(v is None for v in values) else float(sum(values))  # type: ignore[arg-type]
    return f


def scope(run: Run) -> float | None:
    return float(sum(len(t["out_of_scope"]) for t in tasks(run)))  # type: ignore[arg-type]


METRICS: dict[str, tuple[Metric, str]] = {
    "hidden %": (final_hidden_rate, "↑ correctness (all requests, final state)"),
    "regressions": (regressions, "↓ earlier hidden tests lost"),
    "change cost": (change_cost, "↓ lines added+removed in requests 2..n"),
    "mypy err": (last("mypy_errors"), "↓ mypy --strict (final)"),
    "ruff err": (last("ruff_errors"), "↓ ruff (final)"),
    "fcis err": (last("fcis_errors"), "compliance only, not quality"),
    "scope viol.": (scope, "↓ files outside the allowlist"),
    "time s": (total("seconds"), "↓ wall time"),
    "cost $": (total("cost_usd"), "↓ if reported by the tool"),
    "gates": (total("human_gates_proxied"), "human gates passed by the proxy"),
}


def fmt(values: Sequence[float]) -> str:
    if not values:
        return "n/a"
    med = statistics.median(values)
    return f"{med:.1f}" if len(values) == 1 else f"{med:.1f} [{min(values):.1f}–{max(values):.1f}]"


def main(argv: Sequence[str]) -> int:
    runs: list[Run] = [json.loads(p.read_text(encoding="utf-8")) for d in argv for p in sorted(Path(d).glob("*.json"))]
    if not runs:
        print("no results")
        return 1
    groups: dict[tuple[str, str, str], list[Run]] = defaultdict(list)
    for r in runs:
        groups[(str(r["tool"]), str(r["model"]), str(r["cell"]))].append(r)
    header = "| tool / model | cell | n | " + " | ".join(METRICS) + " |"
    print(header)
    print("|" + "---|" * (3 + len(METRICS)))
    for (tool, model, cell), rs in sorted(groups.items()):
        cols = []
        for fn, _ in METRICS.values():
            vals = [v for v in (fn(r) for r in rs) if v is not None]
            cols.append(fmt(vals))
        print(f"| {tool} / {model} | {cell} | {len(rs)} | " + " | ".join(cols) + " |")
    print("\nMetric legend: " + "; ".join(f"**{k}**: {d}" for k, (_, d) in METRICS.items()))
    print("A difference counts only if it exceeds the within-cell spread. N >= 3 per cell is recommended.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
