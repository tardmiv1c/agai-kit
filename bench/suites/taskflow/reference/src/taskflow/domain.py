"""Pure functional core: immutable models and rules. No I/O, no clock, no ids."""

from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import date, datetime
from enum import StrEnum
from typing import Final


class Status(StrEnum):
    TODO = "todo"
    IN_PROGRESS = "in_progress"
    DONE = "done"


ALLOWED: Final = frozenset(
    {(Status.TODO, Status.IN_PROGRESS), (Status.IN_PROGRESS, Status.DONE), (Status.IN_PROGRESS, Status.TODO)}
)
MAX_NAME: Final = 100
MAX_TITLE: Final = 200


@dataclass(frozen=True, slots=True)
class Project:
    id: str
    name: str


@dataclass(frozen=True, slots=True)
class Task:
    id: str
    project_id: str
    title: str
    status: Status
    due: date | None
    created_at: datetime


@dataclass(frozen=True, slots=True)
class Ok[T]:
    value: T


@dataclass(frozen=True, slots=True)
class Err:
    error: str


type Result[T] = Ok[T] | Err


def clean_text(raw: str, limit: int) -> str | None:
    text = raw.strip()
    return text if 0 < len(text) <= limit else None


def parse_due(raw: str | None) -> Result[date | None]:
    if raw is None:
        return Ok(None)
    try:
        return Ok(date.fromisoformat(raw)) if len(raw) == 10 else Err("invalid_due")
    except ValueError:
        return Err("invalid_due")


def parse_status(raw: str) -> Status | None:
    return Status(raw) if raw in Status.__members__.values() else None


def new_project(project_id: str, name: str) -> Result[Project]:
    cleaned = clean_text(name, MAX_NAME)
    return Ok(Project(project_id, cleaned)) if cleaned is not None else Err("invalid_name")


def new_task(task_id: str, project_id: str, title: str, due: str | None, now: datetime) -> Result[Task]:
    cleaned = clean_text(title, MAX_TITLE)
    if cleaned is None:
        return Err("invalid_title")
    match parse_due(due):
        case Ok(value=parsed):
            return Ok(Task(task_id, project_id, cleaned, Status.TODO, parsed, now))
        case Err() as err:
            return err


def transition(task: Task, raw_status: str) -> Result[Task]:
    target = parse_status(raw_status)
    if target is None:
        return Err("invalid_status")
    if (task.status, target) not in ALLOWED:
        return Err("invalid_transition")
    return Ok(replace(task, status=target))


def filter_by_status(tasks: tuple[Task, ...], status: Status | None) -> tuple[Task, ...]:
    return tasks if status is None else tuple(t for t in tasks if t.status is status)


def project_dict(p: Project) -> dict[str, str]:
    return {"id": p.id, "name": p.name}


def task_dict(t: Task) -> dict[str, str | None]:
    return {
        "id": t.id, "project_id": t.project_id, "title": t.title, "status": t.status.value,
        "due": t.due.isoformat() if t.due else None, "created_at": t.created_at.isoformat(),
    }
