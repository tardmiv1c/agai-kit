from __future__ import annotations

import io
import json

import pytest
from taskflow.http import make_wsgi_app


def call(app, method, path, body=None, raw=None):
    data = raw if raw is not None else (json.dumps(body).encode() if body is not None else b"")
    path_info, _, query = path.partition("?")
    environ = {
        "REQUEST_METHOD": method, "PATH_INFO": path_info, "QUERY_STRING": query,
        "CONTENT_LENGTH": str(len(data)), "CONTENT_TYPE": "application/json",
        "wsgi.input": io.BytesIO(data), "SERVER_NAME": "t", "SERVER_PORT": "80", "wsgi.url_scheme": "http",
    }
    status: list[str] = []
    chunks = app(environ, lambda s, h, *a: status.append(s))
    payload = b"".join(chunks)
    return int(status[0].split()[0]), json.loads(payload)


@pytest.fixture
def app(fx):
    return make_wsgi_app(fx)


def test_happy_path(app):
    code, p = call(app, "POST", "/projects", {"name": "Alpha"})
    assert code == 201 and p["name"] == "Alpha"
    code, t = call(app, "POST", f"/projects/{p['id']}/tasks", {"title": "x", "due": None})
    assert code == 201 and t["status"] == "todo"
    code, t2 = call(app, "PATCH", f"/tasks/{t['id']}", {"status": "in_progress"})
    assert code == 200 and t2["status"] == "in_progress"
    code, lst = call(app, "GET", f"/projects/{p['id']}/tasks?status=in_progress")
    assert code == 200 and [x["id"] for x in lst["tasks"]] == [t["id"]]


def test_error_mapping(app):
    _, p = call(app, "POST", "/projects", {"name": "A"})
    _, t = call(app, "POST", f"/projects/{p['id']}/tasks", {"title": "x", "due": None})
    assert call(app, "POST", "/projects", {"name": " "}) == (400, {"error": "invalid_name"})
    assert call(app, "POST", "/projects/nope/tasks", {"title": "x", "due": None}) == (404, {"error": "not_found"})
    assert call(app, "PATCH", f"/tasks/{t['id']}", {"status": "done"}) == (409, {"error": "invalid_transition"})
    assert call(app, "PATCH", f"/tasks/{t['id']}", {"status": "zzz"}) == (400, {"error": "invalid_status"})
    assert call(app, "GET", "/nowhere") == (404, {"error": "no_route"})


def test_malformed_json(app):
    code, body = call(app, "POST", "/projects", raw=b"{not json")
    assert code == 400 and "error" in body
