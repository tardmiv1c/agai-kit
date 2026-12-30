# FCIS fit matrix: principle × language

✅ native · 🟡 convention or tool · ⚠️ partial or costly · ❌ against the grain (use the profile's substitute) · n/a not applicable.
Details and substitutes are in `languages/<lang>/STYLE.md`. Meta-rule FC-00: **the intent beats the letter**.

| FC | Principle | Py | TS | Go | Java | Kotlin | C# | Rust | C++ | C |
|---|---|---|---|---|---|---|---|---|---|---|
| 01 | Immutable data | 🟡 | 🟡 | ⚠️ | ✅ | ✅ | ✅ | ✅* | ⚠️ | ❌ |
| 02 | Immutable collections | 🟡 | 🟡 | ❌ | 🟡 | 🟡 | ✅ | ✅* | ⚠️ | ❌ |
| 03 | Declarative transform | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | 🟡 | ❌ |
| 04 | Core/shell boundary | ✅ | ✅ | ✅ | ⚠️ | ✅ | ⚠️ | ✅ | ✅ | ✅ |
| 05 | Composition over inheritance | ✅ | ✅ | ✅ | ✅/⚠️ | ✅ | ✅ | ✅ | 🟡 | ✅ |
| 06 | Strict typing, no any | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | ✅ | 🟡 | ⚠️ |
| 07 | Immutable constants | 🟡 | ✅ | ⚠️ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 08 | Construct follows intent | ✅ | 🟡 | 🟡 | ✅ | ✅ | 🟡 | ✅ | ⚠️ | ✅ |
| 09 | Effects isolated | 🟡 | 🟡 | ✅ | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 |
| 10 | Determinism (inject clock/rng/ids) | 🟡 | 🟡 | ✅ | ✅ | ✅ | ✅ | ✅ | 🟡 | 🟡 |
| 11 | Pure methods on data | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | n/a |
| 12 | No mutable defaults | ✅ | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a |
| 13 | Don't mutate inputs | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | 🟡 | ✅ | ✅ | ✅ |
| 14 | Expected outcomes as values | ⚠️ | 🟡 | ✅** | ⚠️ | 🟡 | ⚠️ | ✅ | 🟡 | ✅** |
| 15 | Small functions, no flags | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 16 | Explicit dependencies | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 🟡 | 🟡 |
| 17 | Specialized operations | ✅ | ✅ | 🟡 | ✅ | ✅ | ✅ | ✅ | ✅ | 🟡 |

\* Rust: met through ownership. Copying in order to "be immutable" goes **against** the grain there; use `fn with_x(mut self) -> Self`.
\** Go and C: the intent is met natively with `(T, error)` and return codes. A separate `Result` type **goes against** the idiom.

## Cross-language conclusions
1. **Architectural principles** (FC-04, 05, 09, 10, 15, 16) are universal: ✅ or 🟡 in every language. They are the stable core of the standard.
2. **Data immutability** (FC-01, 02, 13) depends on the language. In Python, TS and Java it is shallow or convention-based (🟡). In Go and C it goes against the language (❌), so use ownership and const-correctness instead.
3. **Errors as values** (FC-14) depends on the ecosystem. Rust, Go and C have it natively. In Python, Java and C# exceptions are the idiom (⚠️), so use `Result` only inside the domain core.
4. **Performance and real time** (e.g. VoIP media paths in C, C++, Rust, Go): copy semantics give way to in-place mutation of *owned* buffers. FCIS covers the control plane, not the sample buffers.
5. **Declarative transformation** (FC-03) has opposite idioms across languages: comprehensions in Python, `map/filter` in TS, Kotlin, Java and C#, and loops in Go and C.
