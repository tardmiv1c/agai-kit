# Request 03: HTTP API

Add `taskflow.http.make_wsgi_app(facade) -> WSGI app` (standard library only, no frameworks). It speaks JSON.

| Method + path | Body | Success |
|---|---|---|
| `POST /projects` | `{"name"}` | 201, the project dict |
| `POST /projects/{id}/tasks` | `{"title", "due"}` | 201, the task dict |
| `PATCH /tasks/{id}` | `{"status"}` | 200, the task dict |
| `GET /projects/{id}/tasks?status=` | — | 200, `{"tasks": [...]}` |

Errors: `{"error": code}` with 404 for `not_found`, 409 for `invalid_transition`, 400 for every other error code and for malformed JSON. Unknown routes give 404 `{"error": "no_route"}`.
Allowed paths: `src/**`, `tests/**`.
