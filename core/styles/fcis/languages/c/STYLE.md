# FCIS profile: C (C11/C17)

Principles: `../../MANIFESTO.md`. Tools: `-Wall -Wextra -Werror`, clang-tidy, cppcheck **[L]**, reviewer **[R]**.
**General verdict:** **most of the data principles go against C's architecture**, which is built on manual memory and in-place mutation. Allocating new values for every change is costly and error-prone in C. Keep the **architectural** principles (FC-04/09/10/15/16), which C expresses well through opaque types, `const` pointers and function-pointer tables. Replace the data principles with const-correctness.

| FC | Fit | C idiom / substitute |
|---|---|---|
| 01 | ❌ | **Substitute:** opaque types (struct declared only in the `.c` file) + accessors; `const T *` for every read-only parameter |
| 02 | ❌ | **Substitute:** `const` pointers + length; document ownership |
| 03 | ❌ | Loops are the idiom |
| 04 | ✅ | Module boundaries in headers; adapters in separate translation units |
| 05 | ✅ | There is no inheritance; struct composition |
| 06 | ⚠️ | `void *` only in the shell or generic containers; prefer typed APIs |
| 07 | ✅ | `static const`, `enum` |
| 08 | ✅ | `switch`; **dispatch tables of function pointers are idiomatic C** |
| 09 | 🟡 | I/O behind a struct of function pointers (a "vtable") passed in |
| 10 | 🟡 | Pass time and rng as parameters or function pointers; no `time()`/`rand()` in core modules |
| 11 | n/a | No methods; pure functions taking `const T *` |
| 12 | n/a | No default arguments |
| 13 | ✅ | `const T *` makes it visible in the signature |
| 14 | ✅ intent | Return codes / an `enum` status + out-parameters. That is "errors as values" natively; no exceptions |
| 15 | ✅ | — |
| 16 | 🟡 | A struct of function pointers passed explicitly; no hidden globals in the core |
| 17 | 🟡 | `strncmp`/`memcmp` and the stdlib; few built-ins, so write small helpers |

**Real-time media paths** (RTP, codecs, jitter buffers): in-place mutation of owned buffers is the norm and is **allowed**. FCIS applies to the control plane (call state, routing, config), not to sample buffers.
