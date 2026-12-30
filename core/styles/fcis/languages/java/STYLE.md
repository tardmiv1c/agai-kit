# FCIS profile: Java 21+

Principles: `../../MANIFESTO.md`. Tools: `javac -Xlint`, Error Prone, NullAway, ArchUnit (layer rules) **[L]**, reviewer **[R]**.
**General verdict:** modern Java (records, sealed types, pattern matching) fits the domain core well. The **ecosystem goes against the grain**: Spring, JPA and Jackson rely on inheritance, mutable beans, no-arg constructors and exceptions. Keep them strictly in the shell.

| FC | Fit | Java idiom / substitute |
|---|---|---|
| 01 | ✅ | `record`. It is shallow: copy collections in the compact constructor (`List.copyOf`). There is no native copy-with (JEP 468 is in preview), so write `withX()` by hand |
| 02 | 🟡 | `List.of`, `List.copyOf`, `Map.of` are unmodifiable **at runtime only**; the type is still `List`. Guava `ImmutableList` makes it visible in the type |
| 03 | ✅ | Streams; loops when they are clearer |
| 04 | ⚠️ | JPA entities must be mutable with a no-arg constructor, which **contradicts FC-01**. **Substitute:** entities live only in the adapter layer and are mapped to records. ArchUnit forbids `jakarta.persistence` in the core [L] |
| 05 | ✅ core / ⚠️ ecosystem | Records cannot be extended; use sealed interfaces + records. Framework base classes only in the shell |
| 06 | 🟡 | No raw types, no `Object` as a type in the core; NullAway for null safety |
| 07 | ✅ | `static final` (shallow for collections, so use unmodifiable ones) |
| 08 | ✅ | Sealed interfaces + `switch` pattern matching + record patterns, exhaustive |
| 09 | 🟡 | Interfaces + constructor injection; the effect separation is architectural [L: ArchUnit] |
| 10 | ✅ | Inject `java.time.Clock`, `RandomGenerator` and an ID supplier; ban `Instant.now()`/`UUID.randomUUID()` in the core [L] |
| 11 | ✅ | Pure record methods |
| 12 | ✅ n/a | No default arguments |
| 13 | 🟡 | `final` parameters do not prevent mutation of the object; this is a convention [R] |
| 14 | ⚠️ | **Exceptions, including checked ones, are the core Java idiom.** A sealed `Result` works on Java 21 but goes against the ecosystem. Use it for expected domain outcomes; elsewhere keep exceptions |
| 15 | ✅ | Small methods; no boolean flag parameters |
| 16 | ✅ | Interfaces + constructor injection; no static singletons in the core |
| 17 | ✅ | `Set.contains`, `String.startsWith`, `EnumMap` for dispatch |
