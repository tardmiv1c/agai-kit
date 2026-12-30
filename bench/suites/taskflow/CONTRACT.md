# TaskFlow public contract (binding for every cell; hidden tests use only this)

The module `taskflow.facade` must expose:

```python
def make_facade(clock: Callable[[], datetime], new_id: Callable[[], str], db_path: str | None = None) -> Facade
```

`Facade` has the methods below. Every method returns a **plain dict**:
- success: `{"ok": True, ...payload}`
- expected failure: `{"ok": False, "error": "<code>"}`

Expected failures never raise.

| Method | Success payload | Error codes |
|---|---|---|
| `create_project(name: str)` | `"project": {"id", "name"}` | `invalid_name` (blank or >100 chars after strip) |
| `create_task(project_id: str, title: str, due: str \| None)` (`due` is an ISO date `YYYY-MM-DD`) | `"task": TaskDict` | `not_found`, `invalid_title` (blank or >200 chars after strip), `invalid_due` |
| `change_status(task_id: str, status: str)` | `"task": TaskDict` | `not_found`, `invalid_status`, `invalid_transition` |
| `list_tasks(project_id: str, status: str \| None = None)` | `"tasks": [TaskDict, ...]` in creation order | `not_found`, `invalid_status` |

`TaskDict = {"id", "project_id", "title", "status", "due", "created_at"}`:
- `due` is an ISO date or `None`.
- `created_at` is an ISO datetime taken from `clock()`.
- `title` is stored stripped.

Status values: `todo` → `in_progress` → `done`. `in_progress` → `todo` is allowed. Every other transition is `invalid_transition`. Setting the same status again is `invalid_transition`.
IDs always come from `new_id()`. Time always comes from `clock()`.
