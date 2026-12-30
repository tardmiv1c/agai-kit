# Request 02: persistence

When `db_path` is given, persist projects and tasks in SQLite (standard library `sqlite3`) at that path.
A new facade created with the same `db_path` must see all previously created data, with identical dicts.
When `db_path` is `None`, keep the in-memory behavior. The behavior in `CONTRACT.md` must not change.
Allowed paths: `src/**`, `tests/**`.
