"""End-to-end test of the enforced lifecycle: install the kit into a temp repo, walk S0 → S5 as agent + human,
and check that every guard holds (no code before design, no self-approval, hash-pinned approvals, commit gate)."""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

KIT = Path(__file__).resolve().parents[3]


def run(cwd: Path, *cmd: str, stdin: str | None = None, env: dict[str, str] | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(list(cmd), cwd=cwd, capture_output=True, text=True, input=stdin, check=False,
                          env={**os.environ, **(env or {})})


def gate(cwd: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return run(cwd, sys.executable, ".agai-kit/bin/ai-gate", *args)


def fill(cwd: Path, rel: str, replacements: dict[str, str]) -> None:
    p = cwd / rel
    text = p.read_text(encoding="utf-8")
    for old, new in replacements.items():
        assert old in text, (rel, old)
        text = text.replace(old, new)
    text = re.sub(r"TODO(:[^\n|]*)?", "done", text)
    p.write_text(text, encoding="utf-8")


def approve(cwd: Path, *target: str) -> None:
    r = gate(cwd, "approve", *target, "--by", "tester")
    assert r.returncode == 0, r.stdout + r.stderr


@pytest.fixture
def proj(tmp_path: Path) -> Path:
    run(tmp_path, "git", "init", "-q")
    run(tmp_path, "git", "config", "user.email", "t@t")
    run(tmp_path, "git", "config", "user.name", "t")
    r = run(tmp_path, sys.executable, str(KIT / "bin" / "agai-kit"), "install", ".", "--tools", "claude")
    assert r.returncode == 0, r.stderr
    return tmp_path


def ready_architecture(p: Path) -> None:
    gate(p, "start", "S0")
    fill(p, "docs/00-intake.md", {"Profile: TODO": "Profile: standard"})
    approve(p, "S0")
    gate(p, "start", "S1")
    fill(p, "docs/01-requirements.md", {"Review verdict: PENDING": "Review verdict: PASS"})
    approve(p, "S1")
    gate(p, "start", "S2")
    fill(p, "docs/02-architecture.md", {"Review verdict: PENDING": "Review verdict: PASS",
                                        "| NFR-1 | TODO |": "| NFR-1 | x |\n| NFR-2 | x |\n| NFR-3 | x |\n| NFR-4 | x |\n| NFR-5 | x |"})


def walk_design(p: Path) -> None:
    ready_architecture(p)
    approve(p, "S2")
    gate(p, "start", "S3")
    fill(p, "docs/03-quality.md", {"Review verdict: PENDING": "Review verdict: PASS"})
    approve(p, "S3")
    gate(p, "start", "S4")
    fill(p, "docs/04-plan.md", {"Review verdict: PENDING": "Review verdict: PASS"})
    task = (p / "templates" / "task.md").read_text(encoding="utf-8")
    (p / "tasks" / "T-001-demo.md").write_text(task.replace("T-NNN-short-name", "T-001-demo"), encoding="utf-8")
    approve(p, "S4")


def test_s2_approval_can_accept_explicit_adrs_and_pin_the_result(proj: Path) -> None:
    ready_architecture(proj)
    adr_files = [proj / "adr" / f"ADR-00{i}-example.md" for i in (1, 2)]
    for path in adr_files:
        path.write_text("# Example\n\nStatus: proposed\n", encoding="utf-8")
    ledger = proj / "docs/approvals.jsonl"
    before = ledger.read_text(encoding="utf-8")
    request = gate(proj, "request-approval", "S2")
    assert request.returncode == 3 and "--accept-adrs ADR-001,ADR-002" in request.stdout
    for ids in ("ADR-001", "ADR-001,ADR-123", "ADR-001,ADR-001"):
        assert gate(proj, "approve", "S2", "--accept-adrs", ids).returncode != 0
    assert all("Status: proposed" in path.read_text(encoding="utf-8") for path in adr_files)
    assert ledger.read_text(encoding="utf-8") == before

    approve(proj, "S2", "--accept-adrs", "ADR-001,ADR-002")
    assert all("Status: accepted" in path.read_text(encoding="utf-8") for path in adr_files)
    assert gate(proj, "check", "S2").returncode == 0
    assert "Current stage: S3" in gate(proj, "status").stdout
    adr_files[0].write_text("# Revised\n\nStatus: accepted\n", encoding="utf-8")
    assert gate(proj, "check", "S2").returncode == 1


def make_task_ready(p: Path) -> None:
    fill(p, "tasks/T-001-demo.md", {
        "Allowed files/components:\n- ...": "Allowed files/components:\n- src/app/**",
        "- [ ] AC1: ...": "- [ ] AC1: adds numbers",
        "Spec: inline below / specs/<name>.md": "Spec: add() returns the sum of two numbers.",
        "1. ... (AC1)": "1. write add() (AC1)",
    })
    approve(p, "T-001", "spec")
    approve(p, "T-001", "plan")
    fill(p, "tasks/T-001-demo.md", {"Status: planned": "Status: implementing"})


def test_code_blocked_before_design(proj: Path) -> None:
    assert gate(proj, "guard-edit", "src/app/x.py").returncode == 1
    assert ">>" in gate(proj, "status").stdout and "S0" in gate(proj, "status").stdout
    assert gate(proj, "guard-edit", "docs/anything.md").returncode == 0


def test_cannot_approve_incomplete_stage(proj: Path) -> None:
    gate(proj, "start", "S0")
    r = gate(proj, "approve", "S0", "--by", "tester")
    assert r.returncode == 1 and "TODO" in r.stdout


def test_request_approval_stops_agent(proj: Path) -> None:
    gate(proj, "start", "S0")
    fill(proj, "docs/00-intake.md", {"Profile: TODO": "Profile: lite"})
    r = gate(proj, "request-approval", "S0")
    assert r.returncode == 3 and "ai-gate approve S0" in r.stdout
    assert gate(proj, "check", "S0").returncode == 1


def test_approval_is_hash_pinned(proj: Path) -> None:
    gate(proj, "start", "S0")
    fill(proj, "docs/00-intake.md", {"Profile: TODO": "Profile: lite"})
    approve(proj, "S0")
    assert gate(proj, "check", "S0").returncode == 0
    (proj / "docs/00-intake.md").write_text((proj / "docs/00-intake.md").read_text() + "\nchanged\n")
    assert gate(proj, "check", "S0").returncode == 1


def test_traceability_required(proj: Path) -> None:
    gate(proj, "start", "S0")
    fill(proj, "docs/00-intake.md", {"Profile: TODO": "Profile: lite"})
    approve(proj, "S0")
    gate(proj, "start", "S1")
    fill(proj, "docs/01-requirements.md", {"Review verdict: PENDING": "Review verdict: PASS"})
    approve(proj, "S1")
    gate(proj, "start", "S2")
    fill(proj, "docs/02-architecture.md", {"Review verdict: PENDING": "Review verdict: PASS"})
    r = gate(proj, "check", "S2")
    assert "NFR-2" in r.stdout


def test_full_flow_and_guards(proj: Path) -> None:
    walk_design(proj)
    assert gate(proj, "check", "S4").returncode == 0
    # design done, but no task in implementing -> still blocked
    assert gate(proj, "guard-edit", "src/app/x.py").returncode == 1
    make_task_ready(proj)
    assert gate(proj, "guard-edit", "src/app/x.py").returncode == 0
    assert gate(proj, "guard-edit", "src/other/y.py").returncode == 1
    # Claude hook: block = exit 2
    hook = run(proj, sys.executable, ".agai-kit/bin/ai-gate", "hook-claude",
               stdin=json.dumps({"tool_name": "Write", "tool_input": {"file_path": str(proj / "src/other/y.py")}}))
    assert hook.returncode == 2 and "blocked" in hook.stderr
    # editing the approved spec voids it -> task gate closes again
    t = proj / "tasks/T-001-demo.md"
    t.write_text(t.read_text().replace("AC1: adds numbers", "AC1: adds and subtracts"))
    assert gate(proj, "guard-edit", "src/app/x.py").returncode == 1
    t.write_text(t.read_text().replace("AC1: adds and subtracts", "AC1: adds numbers"))
    assert gate(proj, "guard-edit", "src/app/x.py").returncode == 0
    # product commit blocked until the review is approved and the task is publishing
    (proj / "src/app").mkdir(parents=True)
    (proj / "src/app/x.py").write_text("def add(a: int, b: int) -> int:\n    return a + b\n")
    run(proj, "git", "add", "src/app/x.py")
    assert run(proj, "git", "commit", "-qm", "x").returncode != 0
    fill(proj, "tasks/T-001-demo.md", {
        "| AC1 | | NOT CHECKED | |": "| AC1 | pytest | PASS | 1 passed |",
        "Reviewer verdict: pending": "Reviewer verdict: PASS",
        "Validation (exact commands + results; \"not run\" if not run):\n- none":
            "Validation (exact commands + results; \"not run\" if not run):\n- pytest -q: 1 passed",
        "Status: implementing": "Status: reviewing",
    })
    assert gate(proj, "check", "T-001").returncode == 0
    approve(proj, "T-001", "review")
    fill(proj, "tasks/T-001-demo.md", {"Status: reviewing": "Status: publishing"})
    run(proj, "git", "add", "src/app/x.py", "tasks/T-001-demo.md", "docs")
    r = run(proj, "git", "commit", "-qm", "T-001")
    assert r.returncode == 0, r.stderr
    # S5 passes only when the milestone task is done and approved
    assert gate(proj, "check", "S5").returncode == 1


def test_ledger_is_append_only(proj: Path) -> None:
    gate(proj, "start", "S0")
    fill(proj, "docs/00-intake.md", {"Profile: TODO": "Profile: lite"})
    approve(proj, "S0")
    run(proj, "git", "add", "docs")
    assert run(proj, "git", "commit", "-qm", "s0").returncode == 0
    (proj / "docs/approvals.jsonl").write_text("")
    run(proj, "git", "add", "docs/approvals.jsonl")
    r = run(proj, "git", "commit", "-qm", "tamper")
    assert r.returncode != 0 and "append-only" in r.stderr


def test_bench_proxy_needs_marker(proj: Path) -> None:
    gate(proj, "start", "S0")
    fill(proj, "docs/00-intake.md", {"Profile: TODO": "Profile: lite"})
    env = {"AI_GATE_PROXY": "bench"}
    assert run(proj, sys.executable, ".agai-kit/bin/ai-gate", "request-approval", "S0", env=env).returncode == 3
    (proj / ".agai-kit" / "bench-proxy").write_text("1")
    assert run(proj, sys.executable, ".agai-kit/bin/ai-gate", "request-approval", "S0", env=env).returncode == 0
