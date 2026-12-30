# FCIS profile: C++20/23

Principles: `../../MANIFESTO.md`. Tools: clang-tidy (`cppcoreguidelines-*`, `misc-const-correctness`), `-Wall -Wextra -Werror` **[L]**, reviewer **[R]**.
**General verdict:** partial. Const-correctness and value semantics carry the intent, but `const` data members break assignment and move, and sum types are verbose. **For real-time or low-latency code** (media/RTP paths, audio buffers, embedded), FC-01/02/13 copy semantics **go against the performance architecture**: in-place mutation of *owned* buffers is allowed there.

| FC | Fit | C++ idiom / substitute |
|---|---|---|
| 01 | ⚠️ | Value types with `const` member functions; return modified copies. **Do not** use `const` data members, because they kill move and assignment |
| 02 | ⚠️ | Pass `std::span<const T>` / `const std::vector<T>&`; there are no persistent containers in the stdlib |
| 03 | 🟡 | `std::ranges` / `std::views` (C++20); plain loops are fine |
| 04 | ✅ | Module or namespace boundaries; conversion functions |
| 05 | 🟡 | Inheritance is common in the ecosystem. In the core use composition, concepts and `final`; interfaces only as technical boundaries |
| 06 | 🟡 | No `void*` and no `std::any` in the core; concepts/templates |
| 07 | ✅ | `constexpr`, `const` |
| 08 | ⚠️ | `std::variant` + `std::visit` (verbose), `switch`, a dispatch table with `std::unordered_map` or an array of function objects |
| 09 | 🟡 | Abstract interfaces or templates/concepts for I/O; architectural |
| 10 | 🟡 | Inject a clock (`std::chrono` clock type as a template parameter or interface) and an rng engine |
| 11 | ✅ | `const` member functions |
| 12 | ✅ n/a | Default arguments are values |
| 13 | ✅ | `const T&` parameters make it explicit (cast-away is banned) |
| 14 | 🟡 | `std::expected<T,E>` (C++23) or error codes. Exceptions are often **disabled** in embedded or real-time builds, so `expected` is the idiom there |
| 15 | ✅ | — |
| 16 | 🟡 | Constructor injection; no singletons in the core |
| 17 | ✅ | `contains()` (C++20), `starts_with` (C++20), `<algorithm>` |
