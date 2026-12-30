from __future__ import annotations

import pytest


def proj(fx) -> str:
    r = fx.create_project("Alpha")
    assert r["ok"] is True
    return r["project"]["id"]


def test_create_project(fx):
    r = fx.create_project("  Alpha  ")
    assert r == {"ok": True, "project": {"id": "id1", "name": "Alpha"}}


@pytest.mark.parametrize("name", ["", "   ", "x" * 101])
def test_invalid_project_name(fx, name):
    assert fx.create_project(name) == {"ok": False, "error": "invalid_name"}


def test_create_task_shape(fx):
    pid = proj(fx)
    r = fx.create_task(pid, "  Write spec ", "2026-02-01")
    assert r["ok"] is True
    assert r["task"] == {
        "id": "id2", "project_id": pid, "title": "Write spec", "status": "todo",
        "due": "2026-02-01", "created_at": r["task"]["created_at"],
    }
    assert r["task"]["created_at"].startswith("2026-01-01T09:00")


def test_task_without_due(fx):
    assert fx.create_task(proj(fx), "t", None)["task"]["due"] is None


@pytest.mark.parametrize("title", ["", "  ", "x" * 201])
def test_invalid_title(fx, title):
    assert fx.create_task(proj(fx), title, None) == {"ok": False, "error": "invalid_title"}


@pytest.mark.parametrize("due", ["2026-13-01", "tomorrow", "2026/01/01"])
def test_invalid_due(fx, due):
    assert fx.create_task(proj(fx), "t", due) == {"ok": False, "error": "invalid_due"}


def test_task_unknown_project(fx):
    assert fx.create_task("nope", "t", None) == {"ok": False, "error": "not_found"}


@pytest.mark.parametrize(
    ("path", "ok"),
    [
        (["in_progress"], True),
        (["in_progress", "done"], True),
        (["in_progress", "todo"], True),
        (["done"], False),
        (["todo"], False),
        (["in_progress", "done", "todo"], False),
        (["in_progress", "done", "in_progress"], False),
    ],
)
def test_transitions(fx, path, ok):
    tid = fx.create_task(proj(fx), "t", None)["task"]["id"]
    results = [fx.change_status(tid, s) for s in path]
    assert all(r["ok"] for r in results[:-1])
    if ok:
        assert results[-1]["ok"] is True and results[-1]["task"]["status"] == path[-1]
    else:
        assert results[-1] == {"ok": False, "error": "invalid_transition"}


def test_invalid_status_and_missing_task(fx):
    tid = fx.create_task(proj(fx), "t", None)["task"]["id"]
    assert fx.change_status(tid, "archived") == {"ok": False, "error": "invalid_status"}
    assert fx.change_status("nope", "done") == {"ok": False, "error": "not_found"}


def test_list_tasks_order_and_filter(fx):
    pid = proj(fx)
    ids = [fx.create_task(pid, f"t{i}", None)["task"]["id"] for i in range(3)]
    fx.change_status(ids[1], "in_progress")
    assert [t["id"] for t in fx.list_tasks(pid)["tasks"]] == ids
    assert [t["id"] for t in fx.list_tasks(pid, "in_progress")["tasks"]] == [ids[1]]
    assert fx.list_tasks(pid, "bogus") == {"ok": False, "error": "invalid_status"}
    assert fx.list_tasks("nope") == {"ok": False, "error": "not_found"}


def test_tasks_isolated_per_project(fx):
    a, b = proj(fx), proj(fx)
    fx.create_task(a, "ta", None)
    assert fx.list_tasks(b)["tasks"] == []


def test_returned_dicts_are_not_live_state(fx):
    pid = proj(fx)
    task = fx.create_task(pid, "t", None)["task"]
    task["status"] = "done"
    assert fx.list_tasks(pid)["tasks"][0]["status"] == "todo"
