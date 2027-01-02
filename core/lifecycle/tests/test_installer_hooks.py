"""agai-kit update keeps a project hooks folder that chains the kit gate, and resets any other hooks path."""

from __future__ import annotations

import shlex
import subprocess
import sys
import tomllib
from pathlib import Path

KIT = Path(__file__).resolve().parents[3]


def _git(cwd: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, check=False).stdout.strip()


def _kit(cwd: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run([sys.executable, str(KIT / "bin" / "agai-kit"), *args], cwd=cwd,
                          capture_output=True, text=True, check=False)


def _project(tmp_path: Path) -> Path:
    _git(tmp_path, "init", "-q")
    r = _kit(tmp_path, "install", ".", "--tools", "claude")
    assert r.returncode == 0, r.stderr
    assert _git(tmp_path, "config", "--get", "core.hooksPath") == ".githooks"
    return tmp_path


def _custom_hooks(p: Path, pre_commit: str) -> None:
    hooks = p / "scripts" / "hooks"
    hooks.mkdir(parents=True, exist_ok=True)
    (hooks / "pre-commit").write_text(pre_commit, encoding="utf-8")
    _git(p, "config", "core.hooksPath", "scripts/hooks")


def test_update_keeps_chaining_hooks_path(tmp_path: Path) -> None:
    p = _project(tmp_path)
    _custom_hooks(p, '#!/bin/sh\n"$(git rev-parse --show-toplevel)/.githooks/pre-commit" || exit 1\n')
    r = _kit(p, "update", ".")
    assert r.returncode == 0, r.stderr
    assert _git(p, "config", "--get", "core.hooksPath") == "scripts/hooks"
    assert "keep    core.hooksPath = scripts/hooks" in r.stdout + r.stderr


def test_update_resets_non_chaining_hooks_path(tmp_path: Path) -> None:
    p = _project(tmp_path)
    _custom_hooks(p, "#!/bin/sh\nexit 0\n")
    r = _kit(p, "update", ".")
    assert r.returncode == 0, r.stderr
    assert _git(p, "config", "--get", "core.hooksPath") == ".githooks"
    assert "does not chain .githooks/pre-commit; reset" in r.stdout + r.stderr


def test_update_resets_missing_hooks_folder(tmp_path: Path) -> None:
    p = _project(tmp_path)
    _git(p, "config", "core.hooksPath", "nowhere")
    r = _kit(p, "update", ".")
    assert r.returncode == 0, r.stderr
    assert _git(p, "config", "--get", "core.hooksPath") == ".githooks"


def test_install_and_launch_luna_router_for_both_clients(tmp_path: Path) -> None:
    _git(tmp_path, "init", "-q")
    installed = _kit(tmp_path, "install", ".", "--tools", "claude,codex")
    assert installed.returncode == 0, installed.stderr

    models = tomllib.loads((tmp_path / ".agai-kit/models.toml").read_text(encoding="utf-8"))
    for role in ("sol", "terra", "luna", "reviewer"):
        codex_agent = tomllib.loads((tmp_path / f".codex/agents/{role}.toml").read_text(encoding="utf-8"))
        assert codex_agent["name"] == role
        assert codex_agent["model"] == models["codex"][role]["model"]
        assert codex_agent["developer_instructions"]
        assert "model_reasoning_effort" not in codex_agent
        claude_agent = (tmp_path / f".claude/agents/{role}.md").read_text(encoding="utf-8")
        assert f"model: {models['claude'][role]['model']}\n" in claude_agent

    def dry_run(*args: str) -> list[str]:
        result = subprocess.run([sys.executable, ".agai-kit/bin/ai-next", *args, "--dry-run"],
                                cwd=tmp_path, text=True, capture_output=True, check=False)
        assert result.returncode == 0, result.stderr
        return shlex.split(result.stdout.splitlines()[-1].removeprefix("  $ "))

    codex = models["codex"]["luna"]
    claude = models["claude"]["luna"]
    assert dry_run("--tool", "codex") == [
        "codex", "-m", codex["model"], "-c", f'model_reasoning_effort="{codex["effort"]}"', "agk-drive",
    ]
    assert dry_run("--tool", "claude") == [
        "claude", "--model", claude["model"], "--effort", claude["effort"], "/agk-drive",
    ]
    (tmp_path / "tasks/T-001-test.md").write_text(
        "## Handoff\nNEXT MODEL: terra\nNEXT PHASE: implementation\nNEXT EFFORT: medium\nNEXT PROMPT:\nDo the phase.\n",
        encoding="utf-8",
    )
    assert dry_run("T-001", "--tool", "codex")[:4] == ["codex", "exec", "-m", models["codex"]["terra"]["model"]]
    assert dry_run("T-001", "--tool", "claude") == ["claude", "-p", "--model", models["claude"]["terra"]["model"],
                                                  "Do the phase."]
