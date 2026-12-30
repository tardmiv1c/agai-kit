"""agai-kit update keeps a project hooks folder that chains the kit gate, and resets any other hooks path."""

from __future__ import annotations

import subprocess
import sys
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
