"""Application shell: orchestrates the pure core with the store, clock and id generator."""

from __future__ import annotations

from collections.abc import Callable
from datetime import datetime
from typing import final

from taskflow import domain
from taskflow.domain import Err, Ok, parse_status
from taskflow.store import MemoryStore, SqliteStore, Store

type Reply = dict[str, object]


def fail(code: str) -> Reply:
    return {"ok": False, "error": code}


@final
class Facade:
    def __init__(self, store: Store, clock: Callable[[], datetime], new_id: Callable[[], str]) -> None:
        self._store, self._clock, self._new_id = store, clock, new_id

    def create_project(self, name: str) -> Reply:
        match domain.new_project(self._new_id(), name):
            case Ok(value=project):
                self._store.add_project(project)
                return {"ok": True, "project": domain.project_dict(project)}
            case Err(error=code):
                return fail(code)

    def create_task(self, project_id: str, title: str, due: str | None) -> Reply:
        if self._store.get_project(project_id) is None:
            return fail("not_found")
        match domain.new_task(self._new_id(), project_id, title, due, self._clock()):
            case Ok(value=task):
                self._store.save_task(task)
                return {"ok": True, "task": domain.task_dict(task)}
            case Err(error=code):
                return fail(code)

    def change_status(self, task_id: str, status: str) -> Reply:
        task = self._store.get_task(task_id)
        if task is None:
            return fail("not_found")
        match domain.transition(task, status):
            case Ok(value=updated):
                self._store.save_task(updated)
                return {"ok": True, "task": domain.task_dict(updated)}
            case Err(error=code):
                return fail(code)

    def list_tasks(self, project_id: str, status: str | None = None) -> Reply:
        if self._store.get_project(project_id) is None:
            return fail("not_found")
        wanted = None if status is None else parse_status(status)
        if status is not None and wanted is None:
            return fail("invalid_status")
        tasks = domain.filter_by_status(self._store.tasks_of(project_id), wanted)
        return {"ok": True, "tasks": [domain.task_dict(t) for t in tasks]}


def make_facade(clock: Callable[[], datetime], new_id: Callable[[], str], db_path: str | None = None) -> Facade:
    store: Store = SqliteStore(db_path) if db_path else MemoryStore()
    return Facade(store, clock, new_id)
