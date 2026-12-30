# FCIS profile: Rust (edition 2021+)

Principles: `../../MANIFESTO.md`. Tools: `clippy -D warnings` (+ `disallowed_methods` in `clippy.toml`) **[L]**, reviewer **[R]**.
**General verdict:** the closest natural fit. Bindings are immutable by default, `Result`/`Option` with `?`, enums with `match`, traits, and no inheritance. **One principle goes against the grain:** forcing copy-on-write everywhere. Ownership already prevents *shared* mutation, so owned mutation is idiomatic and safe.

| FC | Fit | Rust idiom / substitute |
|---|---|---|
| 01 | ✅ (adapted) | Immutable by default. **Do not** clone just to imitate immutability: `fn with_name(mut self, n) -> Self` (consume and return) is idiomatic and allocation-free |
| 02 | ✅ (adapted) | Immutable bindings + borrowing. Persistent collections (the `im` crate) are **not idiomatic**; use them only when you really need structural sharing |
| 03 | ✅ | Iterator adapters (`map`, `filter`, `collect`) |
| 04 | ✅ | serde DTOs at the shell; `From`/`TryFrom` for conversion |
| 05 | ✅ | No inheritance; traits + composition |
| 06 | ✅ | No `dyn Any` in the core; generics + trait bounds |
| 07 | ✅ | `const`, `static` |
| 08 | ✅ | `enum` + exhaustive `match`; `HashMap` dispatch only for dynamic keys |
| 09 | 🟡 | Traits for I/O; `async` marks some effects. There is no effect system |
| 10 | ✅ | Inject `impl Rng`, a clock trait and an ID generator; `disallowed_methods` for `SystemTime::now`, `rand::thread_rng` in the core [L] |
| 11 | ✅ | `&self` methods |
| 12 | ✅ n/a | No default arguments |
| 13 | ✅ | `&T` vs `&mut T` in the signature makes mutation explicit and enforced. **Native** |
| 14 | ✅ | `Result<T, E>` + `?`; `panic!` only for bugs |
| 15 | ✅ | — |
| 16 | ✅ | Generics or `&dyn Trait` passed explicitly; no global statics with interior mutability in the core |
| 17 | ✅ | `contains`, `starts_with`, `HashSet` operations, `iter().any()` |
