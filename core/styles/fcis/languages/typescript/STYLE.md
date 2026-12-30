# FCIS profile: TypeScript 5.x

Principles: `../../MANIFESTO.md`. Tools: `tsc --strict`, `typescript-eslint`, `eslint-plugin-functional` **[L]**, reviewer **[R]**.
**General verdict:** a good fit. The type system expresses immutability and discriminated unions well. But it is **compile-time only and shallow**: at runtime it is ordinary mutable JavaScript, and the ecosystem throws exceptions.

| FC | Fit | TS idiom / substitute |
|---|---|---|
| 01 | 🟡 | `readonly` fields, `Readonly<T>`, spread for copies (`{...u, name}`). This is compile-time and shallow. Use `Object.freeze` only at trust boundaries |
| 02 | 🟡 | `ReadonlyArray<T>` / `readonly T[]`, `ReadonlyMap`, `ReadonlySet`. These are types only [L: functional/prefer-readonly-type] |
| 03 | ✅ | `map`/`filter`/`reduce` **are the idiom here**. This is the opposite of Python; prefer them over loops |
| 04 | ✅ | Validate at the boundary with zod/valibot; domain types never import framework types |
| 05 | ✅ | Structural interfaces, composition. Class-based frameworks (NestJS, Angular) stay in the shell |
| 06 | 🟡 | `strict: true`, `noUncheckedIndexedAccess`, no `any` (`@typescript-eslint/no-explicit-any`) [L]; use `unknown` + narrowing |
| 07 | ✅ | `const`, `as const` |
| 08 | 🟡 | No native pattern matching. Use discriminated unions + `switch` with a `never` exhaustiveness check; object-literal dispatch maps |
| 09 | 🟡 | No effect system. Separation is architectural. Effect-TS exists but is a heavy paradigm shift, so it is **not recommended by default** |
| 10 | 🟡 | Inject a clock, rng and id generator. Ban `Date.now`, `new Date()`, `Math.random` and `crypto.randomUUID` in the core (`no-restricted-syntax`) [L] |
| 11 | ✅ | Pure functions over plain data; avoid behavior-rich classes in the core |
| 12 | ✅ n/a | Default parameters are evaluated on every call, so the Python pitfall does not exist |
| 13 | 🟡 | `functional/immutable-data` [L]; `readonly` parameter types |
| 14 | 🟡 | `type Result<T,E> = {ok:true; value:T} \| {ok:false; error:E}`, which is natural with unions. **Limit:** the ecosystem throws and promises reject. Wrap only in the shell, and do not convert every library call |
| 15 | ✅ | Options object instead of bool flags |
| 16 | ✅ | Interfaces passed as parameters or a factory argument; no module-level singletons in the core |
| 17 | ✅ | `includes`, `startsWith`, `Set`/`Map`; native Set algebra only from ES2025 (otherwise small helpers) |
