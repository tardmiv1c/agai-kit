"""Short commands: /agk-approve, /agk-waive, /agk-adopt, /agk-help through the prompt hook, defaults, help and the guided installer."""

from __future__ import annotations

import hashlib
import json
import os
import pty
import subprocess
import sys
from pathlib import Path

import pytest
from test_existing_projects import KIT, adopted, commit_all, gate, git, kit, put, repo, run  # noqa: F401


def typed(p: Path, command: str, args: str = "", event: str = "UserPromptExpansion") -> dict[str, object]:
    payload = json.dumps({"hook_event_name": event, "command_name": command, "command_args": args})
    r = run(p, sys.executable, ".agai-kit/bin/ai-gate", "hook-prompt", stdin=payload)
    assert r.returncode == 0, r.stderr
    return json.loads(r.stdout) if r.stdout else {}


def context(answer: dict[str, object]) -> str:
    out = answer.get("hookSpecificOutput", {})
    return str(out.get("additionalContext", "")) if isinstance(out, dict) else ""


@pytest.fixture
def intake(repo: Path) -> Path:  # noqa: F811
    kit(repo, "install", ".", "--tools", "claude")
    gate(repo, "start", "S0")
    doc = repo / "docs/00-intake.md"
    doc.write_text(doc.read_text().replace("Profile: TODO", "Profile: lite").replace("TODO", "done"))
    return repo


def test_approve_without_arguments_takes_the_only_pending_item(intake: Path) -> None:
    assert "/agk-approve S0" in gate(intake, "status").stdout
    assert "APPROVED S0 by t " in context(typed(intake, "agk-approve"))
    assert gate(intake, "check", "S0").returncode == 0
    assert "Nothing waits" in str(typed(intake, "agk-approve")["reason"])


def test_unfinished_work_is_not_approved(intake: Path) -> None:
    answer = typed(intake, "agk-approve", "S1")
    assert answer["decision"] == "block" and "NOT READY" in str(answer["reason"])


def test_several_pending_items_are_listed_not_guessed(adopted: Path) -> None:  # noqa: F811
    task = (adopted / "templates/task.md").read_text().replace("- [ ] AC1: ...", "- [ ] AC1: x").replace(
        "Allowed files/components:\n- ...", "Allowed files/components:\n- src/**")
    for t in ("T-001", "T-002"):
        put(adopted, f"tasks/{t}-x.md", task.replace("T-NNN-short-name", f"{t}-x"))
    assert "Nothing waits" in str(typed(adopted, "agk-approve")["reason"])          # the specs are still the template
    assert "writes the spec first: T-001, T-002" in gate(adopted, "status").stdout
    assert "spec is not written" in str(typed(adopted, "agk-approve", "T-001 spec")["reason"])
    for t in ("T-001", "T-002"):
        put(adopted, f"tasks/{t}-x.md", task.replace("T-NNN-short-name", f"{t}-x").replace("Spec: inline below / specs/<name>.md", "Do x."))
    reason = str(typed(adopted, "agk-approve")["reason"])
    assert "/agk-approve T-001 spec" in reason and "/agk-approve T-002 spec" in reason
    assert "APPROVED T-002 spec" in context(typed(adopted, "agk-approve", "t-002"))


def test_waiver_covers_only_the_gate_it_names(adopted: Path) -> None:  # noqa: F811
    put(adopted, "tasks/T-001-x.md", (adopted / "templates/task.md").read_text().replace("Status: planned", "Status: implementing"))
    assert typed(adopted, "agk-waive", "T-001 no reason given")["decision"] == "block"
    assert "WAIVED T-001 spec" in context(typed(adopted, "agk-waive", "T-001 spec it's --by design"))
    out = gate(adopted, "check", "T-001").stdout
    assert "'plan' approval" in out and "'spec' approval" not in out


def test_only_a_typed_command_counts(intake: Path) -> None:
    assert typed(intake, "agk-approve", event="PreToolUse") == {}
    assert typed(intake, "other") == {} and typed(intake, "approve", "S0") == {}   # only the kit's own commands
    assert typed(intake, "agk-approve", "S0; rm -rf x")["decision"] == "block"
    assert not (intake / "docs/approvals.jsonl").exists()
    for name in ("approve", "waive", "adopt"):
        assert "disable-model-invocation: true" in (intake / f".claude/skills/agk-{name}/SKILL.md").read_text()
    settings = json.loads((intake / ".claude/settings.json").read_text())
    assert "Bash(*ai-gate hook-prompt*)" in settings["permissions"]["deny"]
    assert settings["hooks"]["UserPromptExpansion"][0]["matcher"] == "agk-approve|agk-waive|agk-adopt|agk-help"


def test_codex_prompt_approval_and_continuation(intake: Path) -> None:
    def submit(prompt: str) -> dict[str, object]:
        payload = json.dumps({"hook_event_name": "UserPromptSubmit", "prompt": prompt})
        result = run(intake, sys.executable, ".agai-kit/bin/ai-gate", "hook-codex-prompt", stdin=payload)
        assert result.returncode == 0, result.stderr
        return json.loads(result.stdout) if result.stdout else {}

    for prompt in ("How do I use agk-approve S0?", "Example:\nagk-approve S0", "agk-approve S0\nExtra text"):
        assert submit(prompt) == {}
    assert submit("agk-approve S9; echo injected")["decision"] == "block"
    assert submit("agk-approve S1")["decision"] == "block"
    assert not (intake / "docs/approvals.jsonl").exists()
    result = context(submit("agk-approve S0"))
    assert "APPROVED S0 by t" in result and "begin the next eligible stage" in result
    assert "Current stage: S1" in gate(intake, "status").stdout


def test_codex_hook_install_preserves_existing_hooks(repo: Path) -> None:  # noqa: F811
    custom = {"hooks": [{"type": "command", "command": "my-local-hook"}]}
    path = put(repo, ".codex/hooks.json", json.dumps({"hooks": {"UserPromptSubmit": [custom]}}))
    commit_all(repo, "custom Codex hook")
    assert kit(repo, "install", ".", "--tools", "codex").returncode == 0
    assert kit(repo, "update", ".").returncode == 0
    entries = json.loads(path.read_text())["hooks"]["UserPromptSubmit"]
    assert len(entries) == 2 and entries[0] == custom
    assert "hook-codex-prompt" in entries[1]["hooks"][0]["command"]


def test_adopt_and_help(repo: Path) -> None:  # noqa: F811
    kit(repo, "install", ".", "--tools", "claude", "--existing")
    assert "/agk-adopt <reason>" in context(typed(repo, "agk-help"))
    assert typed(repo, "agk-adopt")["decision"] == "block"
    assert "ADOPTED by t" in context(typed(repo, "agk-adopt", "live project"))
    assert "/agk-drive" in gate(repo).stdout


def answer(p: Path, *lines: str) -> str:
    parent, child = pty.openpty()
    proc = subprocess.Popen([sys.executable, str(KIT / "bin/agai-kit")], cwd=p, stdin=child, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, text=True)
    os.close(child)
    os.write(parent, ("\n".join(lines) + "\n").encode())
    out = proc.communicate(timeout=60)[0]
    os.close(parent)
    return out


def test_guided_install(repo: Path) -> None:  # noqa: F811
    put(repo, "AGENTS.md", "house rule\n")
    commit_all(repo, "rules")
    assert "Nothing was written" in answer(repo, "y", "n") and not (repo / ".agai-kit").exists()
    assert "/agk-adopt <reason>" in answer(repo, "y", "y", "да")
    assert "house rule" in (repo / "PROJECT.md").read_text() and 'mode = "existing"' in (repo / "agai.toml").read_text()
    assert "Update agai-kit here?" in answer(repo, "n")
    assert git(repo, "config", "core.hooksPath") == ".githooks"


def test_every_command_has_the_prefix_and_old_ones_are_removed(adopted: Path) -> None:  # noqa: F811
    skills = adopted / ".claude/skills"
    names = {p.name for p in skills.iterdir()}
    assert len(names) == 27 and all(n.startswith("agk-") for n in names)
    assert all(f"name: {n}\n" in (skills / n / "SKILL.md").read_text() for n in names)
    # as an earlier kit left it: a command under its old name, recorded in the manifest, and a rule for it
    manifest = adopted / ".agai-kit/manifest.json"
    old = put(adopted, ".claude/skills/drive/SKILL.md", "old\n")
    mine = put(adopted, ".claude/skills/mine/SKILL.md", "mine\n")
    data = json.loads(manifest.read_text())
    entries = data.get("files", data)
    entries[".claude/skills/drive/SKILL.md"] = hashlib.sha256(b"old\n").hexdigest()
    manifest.write_text(json.dumps(data))
    settings = adopted / ".claude/settings.json"
    settings.write_text(settings.read_text().replace('"deny": [', '"deny": ["Bash(*claude*/waive*)",'))
    r = kit(adopted, "update", ".")
    assert r.returncode == 0, r.stderr
    assert not old.parent.exists() and mine.exists()
    assert "Bash(*claude*/waive*)" not in settings.read_text() and "Bash(*claude*/agk-waive*)" in settings.read_text()


def test_the_menu_shows_only_what_a_human_types(adopted: Path) -> None:  # noqa: F811
    skills = {p.parent.name: p.read_text() for p in (adopted / ".claude/skills").glob("*/SKILL.md")}
    shown = {n for n, text in skills.items() if "user-invocable: false" not in text.split("---")[1]}
    assert shown == {"agk-drive", "agk-help", "agk-approve", "agk-waive", "agk-adopt"}
    text = context(typed(adopted, "agk-help"))
    assert all(f"/{n}" in text for n in shown) and "T-001 ..." in text and "S0 ... S7" in text
