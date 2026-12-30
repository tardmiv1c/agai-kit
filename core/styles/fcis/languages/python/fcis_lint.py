#!/usr/bin/env python3
"""fcis-lint: AST checker for the machine-checkable rules of STYLE.md (FC-xx).

Functional core: ``check_source`` and its helpers are pure (source text -> violations).
Imperative shell: ``main`` reads config and files, prints, and sets the exit code.

Usage:
    fcis_lint.py [PATH ...] [--core PREFIX ...] [--format text|json] [--strict] [--no-warnings]

Core packages come from ``--core`` or from ``[tool.fcis-lint] core = [...]`` in pyproject.toml.
Exit code: 1 if any error (or any warning with --strict), else 0.
"""

from __future__ import annotations

import argparse
import ast
import json
import re
import sys
import tomllib
from collections.abc import Iterable, Iterator, Sequence
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Final, Literal

type Severity = Literal["error", "warning"]


@dataclass(frozen=True, slots=True)
class Violation:
    path: str
    line: int
    col: int
    rule: str
    severity: Severity
    message: str


@dataclass(frozen=True, slots=True)
class Config:
    core: tuple[str, ...]
    exclude: tuple[str, ...]


# --------------------------------------------------------------------------- constants

ALLOWED_BASES: Final = frozenset(
    {
        "Protocol", "Generic", "ABC", "Exception", "BaseException", "Enum", "IntEnum",
        "StrEnum", "Flag", "IntFlag", "TypedDict", "NamedTuple",
    }
)
MUTABLE_TYPES: Final = frozenset({"list", "dict", "set", "List", "Dict", "Set", "bytearray", "deque", "defaultdict"})
MUTABLE_FACTORIES: Final = frozenset({"list", "dict", "set", "bytearray", "deque", "defaultdict", "OrderedDict", "Counter"})
MUTATOR_METHODS: Final = frozenset(
    {
        "append", "extend", "insert", "pop", "remove", "clear", "update", "add", "discard",
        "setdefault", "sort", "reverse", "popitem", "appendleft", "extendleft", "popleft",
        "difference_update", "intersection_update", "symmetric_difference_update",
    }
)
IO_MODULES: Final = frozenset(
    {
        "requests", "httpx", "aiohttp", "urllib", "urllib3", "socket", "subprocess", "sqlite3",
        "sqlalchemy", "psycopg", "psycopg2", "asyncpg", "pika", "aio_pika", "redis", "boto3",
        "smtplib", "ftplib", "http", "shutil", "fastapi", "flask", "django", "starlette",
        "aiofiles", "pymongo", "kafka", "aiokafka", "grpc",
    }
)
BOUNDARY_MODULES: Final = frozenset({"pydantic", "sqlmodel", "marshmallow"})
NONDETERMINISTIC_MODULES: Final = frozenset({"random", "secrets"})
CLOCK_FUNCS: Final = frozenset({"time", "time_ns", "monotonic", "monotonic_ns", "perf_counter", "perf_counter_ns", "sleep"})
DATE_FUNCS: Final = frozenset({"now", "utcnow", "today"})
UUID_FUNCS: Final = frozenset({"uuid1", "uuid4"})
IO_BUILTINS: Final = frozenset({"open", "print", "input"})
SUPPRESS_RE: Final = re.compile(r"#\s*fcis:\s*ignore\[(?P<rules>[A-Z0-9\-, ]+)\](?P<reason>.*)$")

ERROR: Final[Severity] = "error"
WARNING: Final[Severity] = "warning"


# --------------------------------------------------------------------------- pure helpers


def dotted_name(node: ast.expr) -> str:
    """Return 'a.b.c' for Name/Attribute chains, '' otherwise."""
    match node:
        case ast.Name(id=name):
            return name
        case ast.Attribute(value=value, attr=attr):
            base = dotted_name(value)
            return f"{base}.{attr}" if base else ""
        case _:
            return ""


def root_name(node: ast.expr) -> str:
    match node:
        case ast.Name(id=name):
            return name
        case ast.Attribute(value=value) | ast.Subscript(value=value):
            return root_name(value)
        case _:
            return ""


def imported_names(tree: ast.Module) -> dict[str, str]:
    """Map local name -> fully qualified origin for every import in the module."""
    names: dict[str, str] = {}
    for node in ast.walk(tree):
        match node:
            case ast.Import(names=aliases):
                names |= {(a.asname or a.name.split(".")[0]): (a.name if a.asname else a.name.split(".")[0]) for a in aliases}
            case ast.ImportFrom(module=str(module), names=aliases):
                names |= {(a.asname or a.name): f"{module}.{a.name}" for a in aliases}
            case _:
                pass
    return names


def qualify(name: str, imports: dict[str, str]) -> str:
    head, _, rest = name.partition(".")
    origin = imports.get(head, head)
    return f"{origin}.{rest}" if rest else origin


def is_dataclass_decorator(node: ast.expr) -> bool:
    target = node.func if isinstance(node, ast.Call) else node
    return dotted_name(target).split(".")[-1] == "dataclass"


def keyword_true(call: ast.expr, name: str) -> bool:
    return isinstance(call, ast.Call) and any(
        kw.arg == name and isinstance(kw.value, ast.Constant) and kw.value.value is True for kw in call.keywords
    )


def base_name(base: ast.expr) -> str:
    target = base.value if isinstance(base, ast.Subscript) else base
    return dotted_name(target).split(".")[-1]


def is_allowed_base(base: ast.expr) -> bool:
    name = base_name(base)
    return name in ALLOWED_BASES or name.endswith(("Error", "Exception", "Warning"))


def annotation_names(node: ast.expr) -> frozenset[str]:
    return frozenset(n.id for n in ast.walk(node) if isinstance(n, ast.Name)) | frozenset(
        n.attr for n in ast.walk(node) if isinstance(n, ast.Attribute)
    )


def is_mutable_value(node: ast.expr) -> bool:
    match node:
        case ast.List() | ast.Dict() | ast.Set() | ast.ListComp() | ast.DictComp() | ast.SetComp():
            return True
        case ast.Call(func=func):
            return dotted_name(func).split(".")[-1] in MUTABLE_FACTORIES
        case _:
            return False


def param_names(fn: ast.FunctionDef | ast.AsyncFunctionDef) -> frozenset[str]:
    a = fn.args
    every = (*a.posonlyargs, *a.args, *a.kwonlyargs, *((a.vararg,) if a.vararg else ()), *((a.kwarg,) if a.kwarg else ()))
    return frozenset(p.arg for p in every) - {"self", "cls"}


def all_args(fn: ast.FunctionDef | ast.AsyncFunctionDef) -> tuple[ast.arg, ...]:
    a = fn.args
    return (*a.posonlyargs, *a.args, *a.kwonlyargs)


def mk(path: str, node: ast.AST, rule: str, severity: Severity, message: str) -> Violation:
    return Violation(path, getattr(node, "lineno", 1), getattr(node, "col_offset", 0) + 1, rule, severity, message)


# --------------------------------------------------------------------------- rules (pure)


def check_dataclasses(tree: ast.Module, path: str) -> Iterator[Violation]:
    """FC-01 frozen+slots dataclasses, FC-02 immutable field types, FC-05 no business inheritance."""
    for cls in (n for n in ast.walk(tree) if isinstance(n, ast.ClassDef)):
        decorators = tuple(d for d in cls.decorator_list if is_dataclass_decorator(d))
        for deco in decorators:
            missing = tuple(k for k in ("frozen", "slots") if not keyword_true(deco, k))
            if missing:
                yield mk(path, deco, "FC-01", ERROR, f"dataclass '{cls.name}' must set {'+'.join(f'{m}=True' for m in missing)}")
        if decorators:
            yield from check_field_types(cls, path)
        yield from (
            mk(path, base, "FC-05", ERROR, f"class '{cls.name}' inherits '{base_name(base)}'; use composition (+@final)")
            for base in cls.bases
            if not is_allowed_base(base)
        )


def check_field_types(cls: ast.ClassDef, path: str) -> Iterator[Violation]:
    for stmt in cls.body:
        if not isinstance(stmt, ast.AnnAssign):
            continue
        bad = annotation_names(stmt.annotation) & MUTABLE_TYPES
        if bad:
            yield mk(path, stmt, "FC-02", ERROR, f"field uses mutable type {sorted(bad)}; use tuple/frozenset/Mapping")
        factory = next(
            (kw.value for kw in getattr(stmt.value, "keywords", ()) if kw.arg == "default_factory"), None
        ) if isinstance(stmt.value, ast.Call) else None
        if factory is not None and dotted_name(factory).split(".")[-1] in MUTABLE_FACTORIES:
            yield mk(path, stmt, "FC-02", ERROR, "mutable default_factory; use tuple/frozenset")


def check_any(tree: ast.Module, path: str, imports: dict[str, str]) -> Iterator[Violation]:
    """FC-06 no Any."""
    for node in ast.walk(tree):
        match node:
            case ast.Name(id=name) if imports.get(name) in {"typing.Any", "typing_extensions.Any"}:
                yield mk(path, node, "FC-06", ERROR, "'Any' is forbidden; use a precise type, Protocol or TypeVar")
            case ast.Attribute(attr="Any", value=ast.Name(id=mod)) if imports.get(mod, mod) in {"typing", "typing_extensions"}:
                yield mk(path, node, "FC-06", ERROR, "'Any' is forbidden; use a precise type, Protocol or TypeVar")
            case _:
                pass


def effect_of_call(qualified: str) -> str:
    """Classify a fully qualified call name; '' if it is not a forbidden effect in pure code."""
    parts = qualified.split(".")
    last = parts[-1]
    match parts:
        case [name] if name in IO_BUILTINS:
            return f"I/O builtin '{name}()'"
        case ["datetime" | "date", *_] if last in DATE_FUNCS:
            return f"clock read '{qualified}()'; pass time as an argument"
        case ["time", *_] if last in CLOCK_FUNCS:
            return f"clock read '{qualified}()'; pass time as an argument"
        case [mod, *_] if mod in NONDETERMINISTIC_MODULES:
            return f"randomness '{qualified}()'; pass a generator as an argument"
        case ["uuid", *_] if last in UUID_FUNCS:
            return f"UUID generation '{qualified}()'; pass an id generator as an argument"
        case ["os", "getenv"] | ["os", "environ", *_]:
            return "environment read; pass settings as an argument"
        case _:
            return ""


def check_core_purity(tree: ast.Module, path: str, imports: dict[str, str]) -> Iterator[Violation]:
    """FC-09/FC-04 no I/O or framework imports in core; FC-10 no clocks/random/uuid/env/I/O calls."""
    for node in ast.walk(tree):
        match node:
            case ast.Import(names=aliases):
                yield from (v for a in aliases if (v := import_violation(path, node, a.name)) is not None)
            case ast.ImportFrom(module=str(module)):
                v = import_violation(path, node, module)
                if v is not None:
                    yield v
            case ast.Call(func=func):
                effect = effect_of_call(qualify(dotted_name(func), imports))
                if effect:
                    yield mk(path, node, "FC-10", ERROR, f"pure core must not perform {effect}")
            case ast.Attribute(value=ast.Name(id="os"), attr="environ"):
                yield mk(path, node, "FC-10", ERROR, "pure core must not read os.environ; pass settings as an argument")
            case _:
                pass


def import_violation(path: str, node: ast.AST, module: str) -> Violation | None:
    top = module.split(".")[0]
    if top in IO_MODULES:
        return mk(path, node, "FC-09", ERROR, f"I/O module '{module}' imported into pure core; move to an adapter behind a Protocol")
    if top in BOUNDARY_MODULES:
        return mk(path, node, "FC-04", ERROR, f"boundary library '{module}' imported into pure core; convert at the shell")
    return None


def check_functions(tree: ast.Module, path: str) -> Iterator[Violation]:
    """FC-12 mutable defaults, FC-13 argument mutation, FC-15 boolean flag parameters."""
    for fn in (n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef | ast.AsyncFunctionDef)):
        defaults = (*fn.args.defaults, *(d for d in fn.args.kw_defaults if d is not None))
        yield from (
            mk(path, d, "FC-12", ERROR, f"mutable default in '{fn.name}'; use None/tuple/frozenset")
            for d in defaults
            if is_mutable_value(d)
        )
        yield from check_mutation(fn, path)
        flags = tuple(a.arg for a in all_args(fn) if a.annotation is not None and dotted_name(a.annotation) == "bool")
        if len(flags) > 2:
            yield mk(path, fn, "FC-15", WARNING, f"'{fn.name}' has {len(flags)} bool flags {list(flags)}; split the function")


def check_mutation(fn: ast.FunctionDef | ast.AsyncFunctionDef, path: str) -> Iterator[Violation]:
    params = param_names(fn)
    for node in ast.walk(fn):
        match node:
            case ast.Call(func=ast.Attribute(value=ast.Name(id=name), attr=attr)) if name in params and attr in MUTATOR_METHODS:
                yield mk(path, node, "FC-13", ERROR, f"argument '{name}' mutated via .{attr}(); return a new object")
            case ast.Assign(targets=targets) | ast.Delete(targets=targets):
                yield from mutated_targets(targets, params, path)
            case ast.AugAssign(target=target) | ast.AnnAssign(target=target):
                yield from mutated_targets((target,), params, path)
            case _:
                pass


def mutated_targets(targets: Sequence[ast.expr], params: frozenset[str], path: str) -> Iterator[Violation]:
    for t in targets:
        if isinstance(t, ast.Subscript | ast.Attribute) and root_name(t) in params:
            yield mk(path, t, "FC-13", ERROR, f"argument '{root_name(t)}' mutated by assignment; return a new object")


def check_idioms(tree: ast.Module, path: str) -> Iterator[Violation]:
    """FC-03 map/filter, FC-17 any(x == y for y in c) -> 'x in c'."""
    for node in ast.walk(tree):
        match node:
            case ast.Call(func=ast.Name(id="map" | "filter" as fname)):
                yield mk(path, node, "FC-03", WARNING, f"{fname}() - prefer a comprehension unless it measurably helps")
            case ast.Call(
                func=ast.Name(id="any"),
                args=[ast.GeneratorExp(elt=ast.Compare(left=left, ops=[ast.Eq()], comparators=[right]), generators=[gen])],
            ) if isinstance(gen.target, ast.Name) and gen.target.id in {dotted_name(left), dotted_name(right)}:
                yield mk(path, node, "FC-17", WARNING, "any(x == y for y in c) - use the 'in' operator")
            case _:
                pass


def suppressions(source: str) -> dict[int, tuple[frozenset[str], str]]:
    return {
        i: (frozenset(r.strip() for r in m["rules"].split(",")), m["reason"].strip())
        for i, line in enumerate(source.splitlines(), start=1)
        if (m := SUPPRESS_RE.search(line)) is not None
    }


def apply_suppressions(violations: Iterable[Violation], source: str, path: str) -> tuple[Violation, ...]:
    sup = suppressions(source)
    kept = tuple(v for v in violations if v.rule not in sup.get(v.line, (frozenset(), ""))[0])
    unexplained = tuple(
        Violation(path, line, 1, "FC-00", WARNING, "suppression without a reason")
        for line, (_, reason) in sup.items()
        if not reason
    )
    return kept + unexplained


def check_source(source: str, path: str, *, is_core: bool) -> tuple[Violation, ...]:
    """Pure entry point: all violations for one module."""
    try:
        tree = ast.parse(source, filename=path)
    except SyntaxError as exc:
        return (Violation(path, exc.lineno or 1, exc.offset or 1, "FC-SYNTAX", ERROR, exc.msg),)
    imports = imported_names(tree)
    general = (*check_any(tree, path, imports), *check_functions(tree, path), *check_idioms(tree, path))
    core = (*check_dataclasses(tree, path), *check_core_purity(tree, path, imports)) if is_core else ()
    ordered = sorted((*general, *core), key=lambda v: (v.line, v.col, v.rule))
    return apply_suppressions(ordered, source, path)


def is_core_path(rel: str, core: Sequence[str]) -> bool:
    return any(rel == c.rstrip("/") or rel.startswith(c.rstrip("/") + "/") for c in core)


def is_excluded(rel: str, exclude: Sequence[str]) -> bool:
    return any(part in exclude for part in Path(rel).parts) or any(Path(rel).match(e) for e in exclude)


def format_text(v: Violation) -> str:
    return f"{v.path}:{v.line}:{v.col}: {v.rule} [{v.severity}] {v.message}"


# --------------------------------------------------------------------------- imperative shell

DEFAULT_EXCLUDE: Final = (".git", ".venv", "venv", "build", "dist", "node_modules", "__pycache__", "migrations", "graphify-out")


def load_config(start: Path) -> tuple[Config, Path]:
    for directory in (start, *start.parents):
        pyproject = directory / "pyproject.toml"
        if pyproject.is_file():
            section = tomllib.loads(pyproject.read_text(encoding="utf-8")).get("tool", {}).get("fcis-lint", {})
            return (
                Config(tuple(section.get("core", ())), tuple(section.get("exclude", ())) + DEFAULT_EXCLUDE),
                directory,
            )
    return Config((), DEFAULT_EXCLUDE), start


def iter_python_files(paths: Sequence[Path]) -> Iterator[Path]:
    for p in paths:
        if p.is_dir():
            yield from sorted(p.rglob("*.py"))
        elif p.suffix == ".py":
            yield p


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="fcis-lint", description=__doc__.split("\n\n")[0])
    parser.add_argument("paths", nargs="*", type=Path, default=[Path(".")])
    parser.add_argument("--core", action="append", default=None, help="core package prefix (repeatable)")
    parser.add_argument("--format", choices=("text", "json"), default="text")
    parser.add_argument("--strict", action="store_true", help="warnings also fail")
    parser.add_argument("--no-warnings", action="store_true")
    args = parser.parse_args(argv)

    config, root = load_config(Path.cwd().resolve())
    core = tuple(args.core) if args.core else config.core
    if not core:
        print("fcis-lint: no core packages configured ([tool.fcis-lint] core or --core); core rules skipped", file=sys.stderr)

    found: list[Violation] = []
    for file in iter_python_files(args.paths):
        resolved = file.resolve()
        rel = resolved.relative_to(root).as_posix() if resolved.is_relative_to(root) else file.as_posix()
        if is_excluded(rel, config.exclude):
            continue
        found.extend(check_source(file.read_text(encoding="utf-8"), rel, is_core=is_core_path(rel, core)))

    shown = tuple(v for v in found if not (args.no_warnings and v.severity == WARNING))
    if args.format == "json":
        print(json.dumps([asdict(v) for v in shown], indent=2))
    else:
        for v in shown:
            print(format_text(v))
        errors = sum(v.severity == ERROR for v in shown)
        print(f"fcis-lint: {errors} error(s), {len(shown) - errors} warning(s)", file=sys.stderr)
    failing = ERROR if not args.strict else None
    return int(any(failing is None or v.severity == failing for v in shown))


if __name__ == "__main__":
    sys.exit(main())
