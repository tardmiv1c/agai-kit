# FCIS profile: C# 12 / .NET 8+

Principles: `../../MANIFESTO.md`. Tools: Roslyn analyzers, `<Nullable>enable</Nullable>`, `TreatWarningsAsErrors`, NetArchTest **[L]**, reviewer **[R]**.
**General verdict:** a good fit. Records with `with`, `System.Collections.Immutable` and pattern matching are all built in. The limits: discriminated unions are not built in, and EF Core and ASP.NET favor mutable classes.

| FC | Fit | C# idiom / substitute |
|---|---|---|
| 01 | ✅ | `record` / `readonly record struct`, `init`, `with` |
| 02 | ✅ | `ImmutableArray<T>`, `ImmutableDictionary`, `FrozenDictionary`. `IReadOnlyList<T>` is only a view |
| 03 | ✅ | LINQ |
| 04 | ⚠️ | EF Core entities are mutable classes; keep them in the infrastructure layer and map to records [L: NetArchTest] |
| 05 | ✅ | `sealed` by default; interfaces |
| 06 | 🟡 | No `dynamic` and no `object` in the core; nullable reference types on |
| 07 | ✅ | `const`, `static readonly` |
| 08 | 🟡 | Switch expressions + patterns. **No closed unions yet**: an abstract record hierarchy does not guarantee exhaustiveness; use a `_ => throw` default or OneOf |
| 09 | 🟡 | DI container + interfaces; the effect separation is architectural |
| 10 | ✅ | Inject `TimeProvider` (.NET 8), `Random` and an ID generator |
| 11 | ✅ | Pure record members |
| 12 | ✅ n/a | Default parameters must be compile-time constants |
| 13 | 🟡 | `in` / `readonly` parameters help for structs; for references it is a convention |
| 14 | ⚠️ | Exceptions are the .NET idiom. A `Result` (FluentResults/OneOf, or your own) only for expected domain outcomes |
| 15 | ✅ | — |
| 16 | ✅ | Constructor injection of interfaces |
| 17 | ✅ | `Contains`, `StartsWith`, `HashSet` set operations, dictionary dispatch |
