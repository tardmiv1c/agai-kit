# FCIS profile: Python 3.12+

Principles: `../../MANIFESTO.md`. This profile keeps the original manifesto's concrete rules.
Enforcement: **[L]** = `fcis_lint.py` (error), **[Lw]** = `fcis_lint.py` (warning), **[T]** = mypy strict, **[R]** = reviewer.
Core packages: `[tool.fcis-lint] core = ["src/<pkg>/domain", ...]` in `pyproject.toml`.

## Fit summary
| FC | Principle | Fit | Python idiom | Note / limit |
|---|---|---|---|---|
| 01 | Immutable data | 🟡 | `@dataclass(frozen=True, slots=True)` + `dataclasses.replace()` [L] | **Shallow**: a frozen dataclass can still hold a mutable list, and `object.__setattr__` bypasses it. `replace()` in hot loops costs allocations |
| 02 | Immutable collections | 🟡 | `tuple`, `frozenset`; `immutables.Map` or `Mapping[K,V]` [L] | The stdlib has no immutable dict. `MappingProxyType` is a read-only *view*, not a value. `immutables` is a third-party dependency |
| 03 | Declarative transform | ✅ | list/dict/set comprehensions, generator expressions; `map`/`filter` only when clearer [Lw] | — |
| 04 | Core/shell + boundary conversion | ✅ | `pydantic.TypeAdapter(...).validate_python / dump_python` at the shell [L: no pydantic in core] | — |
| 05 | Composition over inheritance | ✅ | `@final`, composition. Allowed bases: `Protocol`, `Exception`, `Generic`, `ABC`, `Enum`, `TypedDict`, `NamedTuple` [L] | `@final` is enforced only by the type checker |
| 06 | Strict typing | 🟡 | No `Any` [L]; mypy strict [T] | Hints are not enforced at runtime. Untyped libraries leak `Any`; isolate them in the shell |
| 07 | Constants | 🟡 | `Final` / `Final[T]`; `sys.intern()` only after profiling [R] | `Final` is checked only by the type checker |
| 08 | Construct follows intent | ✅ | `dict` dispatch / `match/case` / `if/elif`; generator vs list as below [R] | `match/case` needs 3.10+ |
| 09 | Effects isolated | 🟡 | I/O behind a `Protocol`, called only from the service/use-case layer or adapters [L: no I/O imports in core] | Python has no effect system, so the separation is architectural only |
| 10 | Determinism | 🟡 | Pass `now`, rng, id-generator and settings as arguments [L: no `datetime.now`, `time.time`, `random`, `uuid4`, `os.environ`, `open/print/input` in core] | — |
| 11 | Pure methods on data | ✅ | Only pure methods computed from own fields [R] | — |
| 12 | No mutable defaults | ✅ | `()` instead of `[]` [L] | This is a classic Python pitfall, so it is strict everywhere |
| 13 | Don't mutate inputs | 🟡 | Return new objects [L: `.append`, item/attribute assignment on parameters] | Not enforced by the language |
| 14 | Expected outcomes as values | ⚠️ | `Result = Ok[T] \| Err[E]`, consumed with `match/case` [R] | **Partly against Python's idiom.** Python is EAFP: the stdlib and frameworks raise exceptions, and there is no `?` operator, so chaining `Result`s is verbose. Use `Result` only for *expected business outcomes inside the core*. Let library and infrastructure exceptions propagate in the shell. Do not wrap every call |
| 15 | Small functions | ✅ | More than 2 `bool` parameters means split the function [Lw] | — |
| 16 | Explicit dependencies | ✅ | `typing.Protocol` (structural) passed as an argument [R] | — |
| 17 | Specialized operations | ✅ | `in`, `startswith(tuple)`, set operators, `min`/`max`, dispatch `dict` [Lw for `any(x==y …)`] | — |

## Rules in detail (original manifesto)

**Data.** Business models use only `@dataclass(frozen=True, slots=True)`. Changes go through `dataclasses.replace()`: `rename_user` changes a user, `create_user` makes a new one. Preferred collections are `tuple`, `frozenset` and `immutables.Map` (`Mapping[K, V]`). Use comprehensions and generator expressions. Use `map()`/`filter()` only when they measurably help. Use `lambda` only for short callbacks such as `lambda x: x.id`.

**Choosing the construct (FC-08).**
- Generator expression: the result goes straight into another function (`sum`, `any`, `tuple`, `frozenset`), or the data is very large.
- List comprehension: you need indexing, the length, or reuse.
- `match/case`: for dataclass, tuple, Enum, `Result`. For `None`, `if value is None` is enough.

| Construct | When |
|---|---|
| `dict` | dispatch on a fixed key, many commands, static mapping, independent handlers, a list expected to grow |
| `match/case` | destructuring dataclass, tuple, Enum, Result |
| `if/elif` | boolean logic, ranges, compound conditions |

**Effects (FC-09/10/16).**
```python
class UserRepository(Protocol):
    def save(self, user: User) -> None: ...

def rename_user(user: User, name: str) -> User:           # pure
    return replace(user, name=name)

def rename_user_use_case(repo: UserRepository, user: User, name: str) -> None:  # orchestration
    repo.save(rename_user(user, name))
```
Pure functions never call `datetime.now()` or random generators. Time, random, UUID, ID generators and settings arrive as arguments.

**Result (FC-14).**
```python
@dataclass(frozen=True, slots=True)
class Ok[T]:
    value: T

@dataclass(frozen=True, slots=True)
class Err[E]:
    error: E

type Result[T, E] = Ok[T] | Err[E]
```

**Typing (FC-06).** mypy config:
```toml
[tool.mypy]
strict = true
disallow_any_generics = true
warn_return_any = true
no_implicit_optional = true
warn_unused_ignores = true
warn_redundant_casts = true
```

**Specialized operations (FC-17).**
- Prefer `role in user_roles` over `any(role == x for x in user_roles)`; use a set when you look up many times.
- `filename.endswith((".pdf", ".docx"))`.
- `bool(a & b)`, `not a.isdisjoint(b)`, `a <= b`.
- Do not build a set for a single lookup.
- Do not replace a short-circuiting `any()` with `max()`.

**Not forbidden.**
- `for` and `while` loops
- comprehensions
- `dict`
- exceptions for exceptional cases
- technical inheritance
- `map()`/`filter()` when they really help

## Lint
`python3 fcis_lint.py [paths] [--core PREFIX] [--format json] [--strict]`.
Suppress with `# fcis: ignore[FC-xx] <reason>`. A suppression without a reason is reported as FC-00.
