from __future__ import annotations


def test_data_survives_new_facade(factory, tmp_path):
    db = str(tmp_path / "tf.db")
    f1 = factory(db)
    pid = f1.create_project("Alpha")["project"]["id"]
    t = f1.create_task(pid, "persist me", "2026-03-01")["task"]
    t2 = f1.change_status(t["id"], "in_progress")["task"]
    f2 = factory(db, prefix="other")
    assert f2.list_tasks(pid)["tasks"] == [t2]


def test_rules_still_apply_after_reload(factory, tmp_path):
    db = str(tmp_path / "tf.db")
    f1 = factory(db)
    pid = f1.create_project("A")["project"]["id"]
    tid = f1.create_task(pid, "t", None)["task"]["id"]
    f1.change_status(tid, "in_progress")
    f1.change_status(tid, "done")
    f2 = factory(db, prefix="x")
    assert f2.change_status(tid, "todo") == {"ok": False, "error": "invalid_transition"}
    assert f2.create_task("missing", "t", None) == {"ok": False, "error": "not_found"}


def test_order_preserved_after_reload(factory, tmp_path):
    db = str(tmp_path / "tf.db")
    f1 = factory(db)
    pid = f1.create_project("A")["project"]["id"]
    ids = [f1.create_task(pid, f"t{i}", None)["task"]["id"] for i in range(5)]
    assert [t["id"] for t in factory(db, prefix="y").list_tasks(pid)["tasks"]] == ids


def test_memory_mode_unchanged(factory):
    f = factory(None)
    pid = f.create_project("A")["project"]["id"]
    assert f.list_tasks(pid) == {"ok": True, "tasks": []}
