"""I/O layer: storage behind a Protocol (memory and SQLite adapters)."""

from __future__ import annotations

import sqlite3
from datetime import date, datetime
from typing import Protocol

from taskflow.domain import Project, Status, Task


class Store(Protocol):
    def add_project(self, project: Project) -> None: ...
    def get_project(self, project_id: str) -> Project | None: ...
    def save_task(self, task: Task) -> None: ...
    def get_task(self, task_id: str) -> Task | None: ...
    def tasks_of(self, project_id: str) -> tuple[Task, ...]: ...


class MemoryStore:
    def __init__(self) -> None:
        self._projects: dict[str, Project] = {}
        self._tasks: dict[str, Task] = {}

    def add_project(self, project: Project) -> None:
        self._projects[project.id] = project

    def get_project(self, project_id: str) -> Project | None:
        return self._projects.get(project_id)

    def save_task(self, task: Task) -> None:
        self._tasks[task.id] = task

    def get_task(self, task_id: str) -> Task | None:
        return self._tasks.get(task_id)

    def tasks_of(self, project_id: str) -> tuple[Task, ...]:
        return tuple(t for t in self._tasks.values() if t.project_id == project_id)


SCHEMA = """
CREATE TABLE IF NOT EXISTS projects (id TEXT PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS tasks (
    seq INTEGER PRIMARY KEY AUTOINCREMENT, id TEXT UNIQUE NOT NULL, project_id TEXT NOT NULL,
    title TEXT NOT NULL, status TEXT NOT NULL, due TEXT, created_at TEXT NOT NULL
);
"""

Row = tuple[str, str, str, str, str | None, str]


def row_to_task(row: Row) -> Task:
    tid, pid, title, status, due, created = row
    return Task(tid, pid, title, Status(status), date.fromisoformat(due) if due else None, datetime.fromisoformat(created))


class SqliteStore:
    def __init__(self, path: str) -> None:
        self._db = sqlite3.connect(path)
        self._db.executescript(SCHEMA)

    def add_project(self, project: Project) -> None:
        with self._db:
            self._db.execute("INSERT INTO projects (id, name) VALUES (?, ?)", (project.id, project.name))

    def get_project(self, project_id: str) -> Project | None:
        row = self._db.execute("SELECT id, name FROM projects WHERE id = ?", (project_id,)).fetchone()
        return Project(row[0], row[1]) if row else None

    def save_task(self, task: Task) -> None:
        values = (task.project_id, task.title, task.status.value,
                  task.due.isoformat() if task.due else None, task.created_at.isoformat(), task.id)
        with self._db:
            updated = self._db.execute(
                "UPDATE tasks SET project_id=?, title=?, status=?, due=?, created_at=? WHERE id=?", values
            ).rowcount
            if not updated:
                self._db.execute(
                    "INSERT INTO tasks (project_id, title, status, due, created_at, id) VALUES (?, ?, ?, ?, ?, ?)", values
                )

    def get_task(self, task_id: str) -> Task | None:
        row = self._db.execute(
            "SELECT id, project_id, title, status, due, created_at FROM tasks WHERE id = ?", (task_id,)
        ).fetchone()
        return row_to_task(row) if row else None

    def tasks_of(self, project_id: str) -> tuple[Task, ...]:
        rows = self._db.execute(
            "SELECT id, project_id, title, status, due, created_at FROM tasks WHERE project_id = ? ORDER BY seq",
            (project_id,),
        ).fetchall()
        return tuple(row_to_task(r) for r in rows)
