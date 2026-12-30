"""One bad and one good sample per automatable rule."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from fcis_lint import check_source  # noqa: E402


def rules(src: str, *, core: bool = True) -> set[str]:
    return {v.rule for v in check_source(src, "x.py", is_core=core)}


@pytest.mark.parametrize(
    ("rule", "bad", "good"),
    [
        ("FC-01", "from dataclasses import dataclass\n@dataclass\nclass A:\n    x: int\n",
         "from dataclasses import dataclass\n@dataclass(frozen=True, slots=True)\nclass A:\n    x: int\n"),
        ("FC-02", "from dataclasses import dataclass\n@dataclass(frozen=True, slots=True)\nclass A:\n    x: list[int]\n",
         "from dataclasses import dataclass\n@dataclass(frozen=True, slots=True)\nclass A:\n    x: tuple[int, ...]\n"),
        ("FC-05", "class A:\n    pass\nclass B(A):\n    pass\n",
         "from typing import Protocol\nclass P(Protocol):\n    pass\nclass E(ValueError):\n    pass\n"),
        ("FC-06", "from typing import Any\ndef f(x: Any) -> None: ...\n", "def f(x: object) -> None: ...\n"),
        ("FC-09", "import requests\n", "import math\n"),
        ("FC-04", "import pydantic\n", "import dataclasses\n"),
        ("FC-10", "from datetime import datetime\ndef f() -> object:\n    return datetime.now()\n",
         "from datetime import datetime\ndef f(now: datetime) -> datetime:\n    return now\n"),
        ("FC-10", "import uuid\ndef f() -> object:\n    return uuid.uuid4()\n",
         "import uuid\ndef f(u: uuid.UUID) -> str:\n    return str(u)\n"),
        ("FC-10", "import random\ndef f() -> int:\n    return random.randint(1, 2)\n",
         "def f(r: int) -> int:\n    return r\n"),
        ("FC-12", "def f(x=[]):\n    return x\n", "def f(x=()):\n    return x\n"),
        ("FC-13", "def f(x: list[int]) -> None:\n    x.append(1)\n",
         "def f(x: tuple[int, ...]) -> tuple[int, ...]:\n    return (*x, 1)\n"),
        ("FC-13", "def f(d: dict[str, int]) -> None:\n    d['a'] = 1\n",
         "def f(d: dict[str, int]) -> dict[str, int]:\n    return {**d, 'a': 1}\n"),
        ("FC-15", "def f(a: bool, b: bool, c: bool) -> None: ...\n", "def f(a: bool, b: bool) -> None: ...\n"),
        ("FC-17", "def f(r: str, rs: tuple[str, ...]) -> bool:\n    return any(r == x for x in rs)\n",
         "def f(r: str, rs: tuple[str, ...]) -> bool:\n    return r in rs\n"),
        ("FC-03", "def f(xs: tuple[int, ...]) -> object:\n    return map(str, xs)\n",
         "def f(xs: tuple[int, ...]) -> tuple[str, ...]:\n    return tuple(str(x) for x in xs)\n"),
    ],
)
def test_rule_bad_and_good(rule: str, bad: str, good: str) -> None:
    assert rule in rules(bad)
    assert rule not in rules(good)


def test_core_rules_skipped_outside_core() -> None:
    assert "FC-09" not in rules("import requests\n", core=False)
    assert "FC-01" not in rules("from dataclasses import dataclass\n@dataclass\nclass A:\n    x: int\n", core=False)


def test_general_rules_apply_outside_core() -> None:
    assert "FC-12" in rules("def f(x=[]):\n    return x\n", core=False)


def test_self_mutation_is_not_argument_mutation() -> None:
    assert "FC-13" not in rules("class A:\n    def __init__(self) -> None:\n        self.x = 1\n", core=False)


def test_suppression_with_reason() -> None:
    assert "FC-12" not in rules("def f(x=[]):  # fcis: ignore[FC-12] legacy API\n    return x\n")


def test_suppression_without_reason_is_reported() -> None:
    assert "FC-00" in rules("def f(x=[]):  # fcis: ignore[FC-12]\n    return x\n")


def test_linter_is_clean_on_itself() -> None:
    src = (Path(__file__).resolve().parents[1] / "fcis_lint.py").read_text(encoding="utf-8")
    assert [v for v in check_source(src, "fcis_lint.py", is_core=False) if v.severity == "error"] == []
