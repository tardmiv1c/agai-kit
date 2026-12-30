# FCIS Manifesto: Immutable Functional Core / Imperative Shell (language-neutral)

This is the core part of the code style. It states **principles**, not syntax. Each language profile (`languages/<lang>/STYLE.md`) shows how each principle `FC-xx` is applied in that language, and how well it fits.

Source: the original *Functional Core / Imperative Shell Manifesto for Python 3.12+* (in Russian; not published here). This file generalizes it. The Python profile keeps the original's concrete rules.

**Goal:** predictable behavior, immutable data, explicit dependencies, minimal side effects, high testability, strict static typing, simple maintenance and refactoring.

## Fit scale (used in every language profile)
| Mark | Meaning | What to do |
|---|---|---|
| ✅ **native** | The language enforces or idiomatically expresses the principle | Apply as written |
| 🟡 **convention** | Possible, but enforced only by discipline, a linter or a library (e.g. shallow immutability) | Apply, and back it with a linter or review |
| ⚠️ **partial** | Possible only in part, or at a noticeable cost (verbosity, performance, fighting the ecosystem) | Apply in the domain core only; the profile names the limit |
| ❌ **against the grain** | Contradicts the language's architecture or established idiom | **Do not force it.** Use the idiomatic substitute the profile names, and keep the *intent* of the principle |

**Meta-rule FC-00: the intent beats the letter.** When a principle is ❌ in a language, follow the profile's substitute. Never port another language's idiom just to satisfy this manifesto. Every deviation must be written down in the profile; deviations are not ad hoc.

## Principles

### I. Data
- **FC-01 Immutable domain data.** Domain values cannot change after construction. A "change" produces a new value (a copy-with-modification).
- **FC-02 Immutable collections in the domain.** Domain collections cannot be mutated in place.
- **FC-03 Declarative transformation.** Transform collections with the language's most readable declarative form. Use higher-order or lambda forms only when they are shorter and clearer.

### II. Architecture
- **FC-04 Functional core, imperative shell.** Pure domain logic sits in the center. Adapters, DTOs, ORM, I/O clients and framework objects sit at the edges. Data is **converted explicitly** at the boundary (validate in, serialize out). Framework or ORM types never enter the core.
- **FC-05 Composition over inheritance.** No inheritance hierarchies in the domain model. Use interfaces/protocols, generics, error types and framework-required base types only as *technical* mechanisms.

### III. Types
- **FC-06 Strict static typing, no escape hatch.** No "any"-type. Use the strictest available checker settings.
- **FC-07 Immutable named constants.** Constants are declared immutable. Micro-optimizations only after profiling.

### IV. Constructs
- **FC-08 Construct follows intent.**
  - A dispatch table for a fixed key→action mapping.
  - Pattern matching for destructuring data, variants and results.
  - Conditionals for boolean logic and ranges.
  - Lazy vs eager collections chosen by how the result is used.

### V. Effects and functions
- **FC-09 Effects are isolated.**
  - DB, HTTP, filesystem, brokers, clock and ID generation live in the I/O layer.
  - Pure code does not know how data is fetched or stored.
  - **A function's signature shows whether it is pure or effectful.** If it does not, the design needs rework.
- **FC-10 Determinism.** Pure code never reads the clock, randomness, environment or global state. Time, random sources, ID generators and settings are **passed in**.
- **FC-11 Data types carry only pure derived behavior.** Methods on data compute only from the object's own fields. Logic that combines objects or produces new state is a separate pure function.

### VI. General
- **FC-12 No shared mutable defaults.**
- **FC-13 Never mutate inputs.** Return new values.
- **FC-14 Expected outcomes are values.** Expected business failures are returned as values, such as a result or variant type, or the language's idiomatic error value. Exceptions or panics are for truly exceptional cases: infrastructure failures, broken invariants, library errors.
- **FC-15 Small single-purpose functions.** If a function needs several boolean flags or has independent branches, split it.
- **FC-16 Explicit dependencies.** Every stateful or effectful dependency is an interface passed in explicitly. No hidden singletons or service locators in the core.
- **FC-17 Use the specialized operation.** Use the built-in operation or data structure that states the intent (membership, prefix/suffix checks, set algebra, min/max, dispatch maps) instead of manual loops. Build a structure only when it pays off.

### VII. Not forbidden
Loops, mutable *local* variables inside a function, exceptions for exceptional cases, technical inheritance and higher-order functions are all allowed **when they are used consciously and do not break the principles above**. Local mutation that never escapes the function does not violate FC-01 or FC-13.

## Where the principles apply
Strictly in the **core**: the domain and pure logic packages declared in `PROJECT.md` / linter config. In the **shell** (adapters, ORM, framework glue), FC-01, FC-02, FC-05, FC-09 and FC-10 are relaxed as far as the framework requires. FC-06, FC-12, FC-13 and FC-15 still apply.

## Language profiles
See `FIT-MATRIX.md` for the overview, and `languages/<lang>/STYLE.md` for details. Each profile gives, for every FC-xx:
- the fit mark
- the concrete idiom
- the substitute, where the mark is ❌
- the enforcement tool (linter rule or reviewer)
