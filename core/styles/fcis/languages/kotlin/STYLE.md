# FCIS profile: Kotlin 2.x

Principles: `../../MANIFESTO.md`. Tools: detekt, ktlint, Konsist (architecture rules) **[L]**, reviewer **[R]**.
**General verdict:** one of the best fits. `val`, `data class` + `copy()`, sealed types with exhaustive `when`, and final-by-default classes all match the principles. The main caveat: read-only is not the same as immutable.

| FC | Fit | Kotlin idiom / substitute |
|---|---|---|
| 01 | ✅ | `data class` with `val` only, `copy()` |
| 02 | 🟡 | `List`/`Map` are **read-only interfaces, not immutable**; they can be a `MutableList` underneath. Use `kotlinx.collections.immutable` for real guarantees |
| 03 | ✅ | `map`/`filter`/`fold`, `Sequence` for lazy processing |
| 04 | ✅ | kotlinx.serialization DTOs at the shell, mapped to domain types |
| 05 | ✅ | Classes are `final` by default; `open` only in the shell |
| 06 | 🟡 | Avoid `Any` / `Any?` in core signatures (detekt) [L] |
| 07 | ✅ | `const val`, top-level `val` |
| 08 | ✅ | `sealed interface` + exhaustive `when`; `Map<K, () -> R>` dispatch |
| 09 | 🟡 | Interfaces; `suspend` marks async effects but is not an effect system |
| 10 | ✅ | Inject `Clock` (kotlinx-datetime), `Random` and an ID generator |
| 11 | ✅ | Pure members and extension functions |
| 12 | ✅ n/a | Default parameters are evaluated on every call |
| 13 | 🟡 | Parameters are `val`, but the objects they point to can still be mutable; take read-only types [R] |
| 14 | 🟡 | A sealed `Outcome` type is natural. **Note:** `kotlin.Result` is meant for caught exceptions, not domain errors. Arrow `Either` is optional; coroutines propagate exceptions |
| 15 | ✅ | Named arguments make some flags readable, but still split the function |
| 16 | ✅ | Constructor injection of interfaces; avoid `object` singletons in the core |
| 17 | ✅ | `in`, `startsWith`, `intersect`/`union`, `any {}`/`none {}` |
