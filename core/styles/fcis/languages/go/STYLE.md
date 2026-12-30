# FCIS profile: Go 1.22+

Principles: `../../MANIFESTO.md`. Tools: `go vet`, `staticcheck`, `golangci-lint` (forbidigo, exhaustive, gocritic) **[L]**, reviewer **[R]**.
**General verdict:** Go fits FC-04/05/09/16 natively, because interfaces are implicit and the language has no inheritance. Go has **no immutability and no sum types**, and its idiom is explicit loops and `(T, error)`. The data-immutability principles (FC-01/02/03) therefore only partly fit, or go against the language.

| FC | Fit | Go idiom / substitute |
|---|---|---|
| 01 | ⚠️ | No immutable structs. **Substitute:** value types (pass and return by value), unexported fields + a constructor + getters, `WithX()` methods that return a modified copy. Do not try to fake deep immutability |
| 02 | ❌ | Slices and maps are always mutable, and sharing them aliases. **Substitute:** ownership by convention. Never expose internal slices or maps. Use `slices.Clone` / `maps.Clone` at boundaries, and return copies |
| 03 | ❌ | No comprehensions. Functional `Map/Filter` helpers are **not idiomatic**. **Substitute:** a plain `for` loop in a small, well-named function, plus the `slices` package (`slices.ContainsFunc`, `slices.SortFunc`) |
| 04 | ✅ | Packages + `internal/`. Explicit DTO↔domain conversion functions. `encoding/json` tags only on shell DTOs |
| 05 | ✅ | There is no inheritance. Do not use struct embedding to simulate "is-a" in the domain [R] |
| 06 | 🟡 | Avoid `any` / `interface{}` in the core (forbidigo) [L]. Use generics with constraints |
| 07 | ⚠️ | `const` exists only for primitives and strings. **Substitute:** an unexported `var` + an accessor func for composites |
| 08 | 🟡 | `switch`, type switch, `map[K]func` dispatch. No sum types: **substitute** with a sealed interface (an unexported marker method) + type switch, and the `exhaustive` linter [L] |
| 09 | ✅ | Small, consumer-defined interfaces; I/O only in adapters and services. The signature shows effects through `context.Context`, `io.Reader` and `error` |
| 10 | ✅ | Inject `func() time.Time` / a `Clock` interface, `*rand.Rand` and an ID generator. Forbid `time.Now`, `rand.*` and `os.Getenv` in core packages (forbidigo) [L] |
| 11 | ✅ | Value-receiver methods computed from own fields |
| 12 | ✅ n/a | No default arguments. Beware of nil maps in zero values |
| 13 | 🟡 | Slices and maps passed in alias the caller's data. Do not mutate them; clone first [R] |
| 14 | ✅ intent / ❌ `Result` type | **A generic `Result[T]` goes against Go.** The idiomatic form is `(T, error)` with domain error types and sentinel errors, checked with `errors.Is/As`, and that already makes errors values. `panic` is only for programmer bugs |
| 15 | ✅ | Small functions; options structs instead of bool flags |
| 16 | ✅ | Interfaces passed through constructors; no package-level singletons in the core |
| 17 | 🟡 | `slices.Contains`, `strings.HasPrefix`; a set is `map[K]struct{}`. There is no built-in set algebra, so write small helpers |
