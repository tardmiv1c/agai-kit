"""HTTP adapter (WSGI, stdlib only). Boundary: JSON in/out, error-code mapping."""

from __future__ import annotations

import json
import re
from collections.abc import Callable, Iterable
from typing import Final
from urllib.parse import parse_qs

from taskflow.facade import Facade, Reply

type StartResponse = Callable[[str, list[tuple[str, str]]], object]
type Environ = dict[str, object]

STATUS_TEXT: Final = {200: "200 OK", 201: "201 Created", 400: "400 Bad Request", 404: "404 Not Found", 409: "409 Conflict"}
ERROR_CODES: Final = {"not_found": 404, "invalid_transition": 409}
TASKS_OF: Final = re.compile(r"^/projects/([^/]+)/tasks$")
TASK: Final = re.compile(r"^/tasks/([^/]+)$")


def body_json(environ: Environ) -> dict[str, object] | None:
    stream = environ["wsgi.input"]
    length = int(str(environ.get("CONTENT_LENGTH") or 0))
    raw = stream.read(length) if hasattr(stream, "read") else b""
    try:
        data = json.loads(raw or b"{}")
    except ValueError:
        return None
    return data if isinstance(data, dict) else None


def to_http(reply: Reply, key: str, created: bool = False) -> tuple[int, object]:
    if reply["ok"]:
        return (201 if created else 200), reply[key]
    code = str(reply["error"])
    return ERROR_CODES.get(code, 400), {"error": code}


def route(facade: Facade, method: str, path: str, environ: Environ) -> tuple[int, object]:
    if method == "GET" and (m := TASKS_OF.match(path)):
        status = parse_qs(str(environ.get("QUERY_STRING", ""))).get("status", [None])[0]
        reply = facade.list_tasks(m[1], status)
        return to_http({**reply, "body": {"tasks": reply.get("tasks")}}, "body")
    body = body_json(environ)
    if method in {"POST", "PATCH"} and body is None:
        return 400, {"error": "malformed_json"}
    data = body or {}
    if method == "POST" and path == "/projects":
        return to_http(facade.create_project(str(data.get("name", ""))), "project", created=True)
    if method == "POST" and (m := TASKS_OF.match(path)):
        due = data.get("due")
        return to_http(facade.create_task(m[1], str(data.get("title", "")), None if due is None else str(due)), "task", True)
    if method == "PATCH" and (m := TASK.match(path)):
        return to_http(facade.change_status(m[1], str(data.get("status", ""))), "task")
    return 404, {"error": "no_route"}


def make_wsgi_app(facade: Facade) -> Callable[[Environ, StartResponse], Iterable[bytes]]:
    def app(environ: Environ, start_response: StartResponse) -> Iterable[bytes]:
        code, payload = route(facade, str(environ["REQUEST_METHOD"]), str(environ["PATH_INFO"]), environ)
        start_response(STATUS_TEXT[code], [("Content-Type", "application/json")])
        return [json.dumps(payload).encode()]

    return app
