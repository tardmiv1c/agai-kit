from __future__ import annotations

import itertools
from collections.abc import Callable, Iterator
from datetime import datetime, timedelta

import pytest
from taskflow.facade import make_facade


class Clock:
    def __init__(self) -> None:
        self.now = datetime(2026, 1, 1, 9, 0, 0)

    def __call__(self) -> datetime:
        self.now += timedelta(seconds=1)
        return self.now


def id_gen(prefix: str = "id") -> Callable[[], str]:
    counter = itertools.count(1)
    return lambda: f"{prefix}{next(counter)}"


@pytest.fixture
def fx() -> Iterator[object]:
    yield make_facade(Clock(), id_gen())


@pytest.fixture
def factory() -> Callable[..., object]:
    return lambda db_path=None, prefix="id": make_facade(Clock(), id_gen(prefix), db_path)
