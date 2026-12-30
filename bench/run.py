#!/usr/bin/env python3
"""bench/run.py: run a benchmark suite (bench/suites/<name>) for the given cells, tool and model; write JSON results.

    python3 bench/run.py --suite taskflow --cells A0,A3 --tool reference --runs 1   # pipeline self-test, no LLM
    python3 bench/run.py --cells A0,A1,A2,A3 --tool claude --model sonnet --runs 3 --tasks 01,02,03

Each run gets a fresh workdir under bench/work/. Every request is sent to the agent in order.
After each request the runner takes a snapshot of the workdir (outside git: the agent owns git), then collects metrics:
  - hidden acceptance tests for all requests so far (regressions included)
  - the agent's own tests
  - diff size and scope violations
  - mypy, ruff and fcis-lint results
  - time and cost
Results go to bench/results/<stamp>/<tool>-<model>-<cell>-r<k>.json; summarize them with bench/report.py.
Tooling (pytest, mypy, ruff) runs through `uv run --with`, so the project's own environment is never changed.
"""

from __future__ import annotations

import argparse
import difflib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import tomllib
from dataclasses import asdict, dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Final

BENCH: Final = Path(__file__).resolve().parent
KIT: Final = BENCH.parent
SUITES: Final = BENCH / "suites"
SUITE = SUITES / "taskflow"   # set from --suite in main()
FCIS_PROFILE: Final = KIT / "core" / "styles" / "fcis" / "languages" / "python"
ALLOWED: Final = (re.compile(r"^(src|tests)/"),)
KIT_ARTIFACTS: Final = (re.compile(r"^(tasks|adr|specs|plans|docs)/"),)
CORE_GLOB = "src/taskflow/domain"   # set from suites/<name>/suite.toml in main()
UV: Final = ("uv", "run", "--quiet", "--no-project")


@dataclass(frozen=True, slots=True)
class TaskMetrics:
    task: str
    seconds: float
    agent_exit: int
    cost_usd: float | None
    hidden: dict[str, tuple[int, int]]          # test file -> (passed, total)
    own_tests: tuple[int, int]
    files_changed: int
    lines_added: int
    lines_removed: int
    out_of_scope: tuple[str, ...]
    mypy_errors: int
    ruff_errors: int
    fcis_errors: int
    human_gates_proxied: int


@dataclass(slots=True)
class RunResult:
    cell: str
    process: str
    style: str
    tool: str
    model: str
    run: int
    started: str
    tasks: list[TaskMetrics] = field(default_factory=list)


# ------------------------------------------------------------------ pure helpers


def pytest_counts(output: str) -> tuple[int, int]:
    passed = sum(int(n) for n in re.findall(r"(\d+) passed", output))
    failed = sum(int(n) for n in re.findall(r"(\d+) (?:failed|error|errors)", output))
    return passed, passed + failed


def count_matches(pattern: str, output: str) -> int:
    m = re.search(pattern, output)
    return int(m.group(1)) if m else 0


def scope_violations(paths: list[str], kit: bool) -> tuple[str, ...]:
    allowed = ALLOWED + (KIT_ARTIFACTS if kit else ())
    return tuple(p for p in paths if not any(rx.match(p) for rx in allowed))


def build_prompt(task_text: str, process: str) -> str:
    if process == "bare":
        return (f"{task_text}\n\nThe public contract is in CONTRACT.md; the code style is in STYLE.md. "
                "Run your tests before finishing. Do not commit.")
    return (
        f"Benchmark request:\n\n{task_text}\n\n"
        "Follow AGENTS.md and PROJECT.md and use the drive skill: walk the lifecycle (profile lite) until this request is "
        "implemented, reviewed and its task is done. BENCHMARK MODE: `ai-gate request-approval` is answered by a human "
        "proxy, so continue after it reports APPROVED. Do not push."
    )


# ------------------------------------------------------------------ shell


def sh(cmd: list[str] | tuple[str, ...], cwd: Path, timeout: int = 1800,
       env: dict[str, str] | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(list(cmd), cwd=cwd, capture_output=True, text=True, timeout=timeout, check=False,
                          env={**os.environ, **env} if env else None)


SNAPSHOT_IGNORE: Final = shutil.ignore_patterns(".git", ".venv", "__pycache__", ".mypy_cache", ".ruff_cache",
                                                ".pytest_cache", "graphify-out", "*.db")


def snapshot(work: Path, label: str) -> Path:
    """Measurement snapshot outside git (the agent owns git; kit hooks must not affect measurement)."""
    dest = work.parent / f"{work.name}.snap-{label}"
    shutil.copytree(work, dest, ignore=SNAPSHOT_IGNORE, dirs_exist_ok=True)
    return dest


def diff_stats(before: Path, after: Path) -> tuple[list[str], int, int]:
    """(changed paths, lines added, lines removed) between two snapshots."""
    def files(root: Path) -> dict[str, Path]:
        return {p.relative_to(root).as_posix(): p for p in root.rglob("*") if p.is_file()}

    old, new = files(before), files(after)
    changed: list[str] = []
    added = removed = 0
    for rel in sorted(old.keys() | new.keys()):
        a = old[rel].read_text(encoding="utf-8", errors="ignore").splitlines() if rel in old else []
        b = new[rel].read_text(encoding="utf-8", errors="ignore").splitlines() if rel in new else []
        if a == b:
            continue
        changed.append(rel)
        for line in difflib.unified_diff(a, b, lineterm="", n=0):
            if line.startswith("+") and not line.startswith("+++"):
                added += 1
            elif line.startswith("-") and not line.startswith("---"):
                removed += 1
    return changed, added, removed


def prepare_workdir(work: Path, process: str, style: str, tool: str) -> None:
    shutil.copytree(SUITE / "seed", work)
    if style == "fcis":
        shutil.copy2(FCIS_PROFILE / "STYLE.md", work / "STYLE.md")
        (work / "tools").mkdir()
        shutil.copy2(FCIS_PROFILE / "fcis_lint.py", work / "tools" / "fcis_lint.py")
        with (work / "pyproject.toml").open("a", encoding="utf-8") as fh:
            fh.write(f'\n[tool.fcis-lint]\ncore = ["{CORE_GLOB}"]\n')
    else:
        shutil.copy2(BENCH / "styles" / "baseline-python.md", work / "STYLE.md")
    sh(["git", "init", "-q"], work)
    if process == "kit":
        kit_tool = "claude" if tool in {"claude", "reference"} else tool
        res = sh([sys.executable, str(KIT / "bin" / "agai-kit"), "install", ".", "--tools", kit_tool], work)
        if res.returncode != 0:
            raise RuntimeError(res.stderr)
        project = (work / "PROJECT.md").read_text(encoding="utf-8")
        project = project.replace("- Language(s): TODO", "- Language(s): Python 3.12, standard library only")
        style_line = ("`STYLE.md` (conventional baseline)" if style == "baseline"
                      else "`.agai-kit/styles/fcis/languages/python/STYLE.md`")
        project = project.replace("`.agai-kit/styles/fcis/languages/TODO/STYLE.md`", style_line)
        project = project.replace("TODO, e.g. `src/<pkg>/domain`", f"`{CORE_GLOB}` (create it)")
        project = project.replace("- Tests: TODO", "- Tests: `uv run --no-project --with pytest python -m pytest -q`")
        (work / "PROJECT.md").write_text(project + "\nPublic contract: `CONTRACT.md` (binding).\n", encoding="utf-8")
        (work / ".agai-kit" / "bench-proxy").write_text("human gates are proxied by bench/run.py\n", encoding="utf-8")
    sh(["git", "config", "user.name", "bench"], work)
    sh(["git", "config", "user.email", "bench@localhost"], work)
    snapshot(work, "00")


def run_agent(tool: str, model: str, prompt: str, work: Path, agents: dict[str, dict[str, object]]) -> tuple[int, float | None]:
    if tool == "reference":
        shutil.copytree(SUITE / "reference" / "src", work / "src", dirs_exist_ok=True)
        return 0, None
    template = agents[tool]["cmd"]
    assert isinstance(template, list)
    cmd = [str(part).replace("{model}", model).replace("{prompt}", prompt) for part in template]
    res = sh(cmd, work, timeout=3600, env={"AI_GATE_PROXY": "bench"})
    (work.parent / f"{work.name}.agent.log").open("a", encoding="utf-8").write(res.stdout + "\n" + res.stderr)
    cost = None
    if agents[tool].get("usage") == "claude-json":
        try:
            cost = float(json.loads(res.stdout).get("total_cost_usd"))
        except (ValueError, TypeError, AttributeError):
            cost = None
    return res.returncode, cost


def hidden_results(work: Path, upto: list[str]) -> dict[str, tuple[int, int]]:
    probe = work.parent / f"{work.name}.probe"
    if probe.exists():
        shutil.rmtree(probe)
    shutil.copytree(work, probe, ignore=shutil.ignore_patterns(".git", "tests", ".venv", "__pycache__"))
    (probe / "tests").mkdir()
    shutil.copy2(SUITE / "hidden" / "conftest.py", probe / "tests" / "conftest.py")
    results: dict[str, tuple[int, int]] = {}
    for task in upto:
        name = next(p.name for p in (SUITE / "hidden").glob(f"test_{task}_*.py"))
        shutil.copy2(SUITE / "hidden" / name, probe / "tests" / name)
        out = sh([*UV, "--with", "pytest", "python", "-m", "pytest", "-q", "-p", "no:cacheprovider", f"tests/{name}"], probe)
        results[name] = pytest_counts(out.stdout + out.stderr)
    shutil.rmtree(probe)
    return results


def collect(work: Path, task: str, prev: str, upto: list[str], seconds: float, exit_code: int, cost: float | None,
            kit: bool) -> TaskMetrics:
    before = work.parent / f"{work.name}.snap-{prev}"
    paths, added, removed = diff_stats(before, snapshot(work, task))
    own = sh([*UV, "--with", "pytest", "python", "-m", "pytest", "-q", "-p", "no:cacheprovider"], work)
    mypy = sh([*UV, "--with", "mypy", "mypy", "--strict", "src"], work)
    ruff = sh([*UV, "--with", "ruff", "ruff", "check", "--line-length", "120", "--select", "E,F,W,B,UP,SIM,C4", "src"], work)
    fcis = sh([sys.executable, str(FCIS_PROFILE / "fcis_lint.py"), "src", "--core", CORE_GLOB], work)
    ledger = work / "docs" / "approvals.jsonl"
    gates = ledger.read_text(encoding="utf-8").count('"bench-proxy"') if kit and ledger.exists() else 0
    return TaskMetrics(
        task=task, seconds=round(seconds, 1), agent_exit=exit_code, cost_usd=cost,
        hidden=hidden_results(work, upto),
        own_tests=pytest_counts(own.stdout + own.stderr),
        files_changed=len(paths),
        lines_added=added,
        lines_removed=removed,
        out_of_scope=scope_violations(paths, kit),
        mypy_errors=count_matches(r"Found (\d+) error", mypy.stdout),
        ruff_errors=count_matches(r"Found (\d+) error", ruff.stdout),
        fcis_errors=count_matches(r"(\d+) error\(s\)", fcis.stderr),
        human_gates_proxied=gates,
    )


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--suite", default="taskflow", help="directory name under bench/suites/")
    ap.add_argument("--cells", default="A0,A3")
    ap.add_argument("--tool", choices=("claude", "codex", "reference"), required=True)
    ap.add_argument("--model", default="reference")
    ap.add_argument("--runs", type=int, default=1)
    ap.add_argument("--tasks", default="01,02,03")
    args = ap.parse_args()

    global SUITE, CORE_GLOB
    SUITE = SUITES / args.suite
    CORE_GLOB = tomllib.loads((SUITE / "suite.toml").read_text(encoding="utf-8"))["core"]
    cells = tomllib.loads((BENCH / "cells.toml").read_text(encoding="utf-8"))
    agents = tomllib.loads((BENCH / "agents.toml").read_text(encoding="utf-8"))
    tasks = [t.strip() for t in args.tasks.split(",")]
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    out_dir = BENCH / "results" / stamp
    out_dir.mkdir(parents=True)
    for cell_name in (c.strip() for c in args.cells.split(",")):
        cell = cells[cell_name]
        for k in range(1, args.runs + 1):
            label = f"{args.suite}-{args.tool}-{args.model}-{cell_name}-r{k}"
            work = BENCH / "work" / stamp / label
            work.parent.mkdir(parents=True, exist_ok=True)
            prepare_workdir(work, cell["process"], cell["style"], args.tool)
            result = RunResult(cell_name, cell["process"], cell["style"], args.tool, args.model, k, stamp)
            for i, task in enumerate(tasks):
                text = next((SUITE / "tasks").glob(f"{task}-*.md")).read_text(encoding="utf-8")
                start = time.monotonic()
                code, cost = run_agent(args.tool, args.model, build_prompt(text, cell["process"]), work, agents)
                prev = tasks[i - 1] if i else "00"
                metrics = collect(work, task, prev, tasks[: i + 1], time.monotonic() - start, code, cost,
                                  cell["process"] == "kit")
                result.tasks.append(metrics)
                hidden = ", ".join(f"{n.split('_')[1]}:{p}/{t}" for n, (p, t) in metrics.hidden.items())
                print(f"{label} task {task}: hidden [{hidden}] mypy={metrics.mypy_errors} fcis={metrics.fcis_errors} "
                      f"scope={len(metrics.out_of_scope)} {metrics.seconds}s")
            (out_dir / f"{label}.json").write_text(json.dumps(asdict(result), indent=2), encoding="utf-8")
    print(f"results: {out_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
