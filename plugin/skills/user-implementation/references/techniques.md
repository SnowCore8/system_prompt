# Safe Techniques

This file defines the source of safe refactoring techniques, single-step equivalence, automated-refactoring preference, and inverse techniques, avoiding large hand-written rewrites losing equivalence, or steps changing public interfaces mixing into a refactor. After completion, confirm every technique is identifiable in the diff and its rollback method is noted.

## Technique list

- Safe techniques are taken from Fowler's "Refactoring" (2nd edition) catalog, for example extract method or class, inline, move, rename, and replace magic literal.
- Equivalent transformations within one logical unit may be merged into one commit, but every technique must be identifiable in the diff.
- Behavior changes must be committed separately; **do not merge them into a refactor commit**.
- Common techniques must have an explicit inverse technique (inline is the dual of extract, rename is the dual of rename back), so a problem can be reversed.
- Steps without an inverse technique must state the rollback method.

## Execution method

- Prefer the automated refactoring provided by the language or IDE, because it guarantees synchronized symbol-reference updates; string-serialized fields, configuration, and reflection references still need separate checking.
- For hand-performed renames, check all references, including tests, documentation, configuration, and serialized fields.
- **Do not pass off a large hand-written rewrite as a refactor**: without equivalent steps there is no verification, and an error cannot be located to a single step.
- Mechanically safe steps must come first, then structural adjustments.
- Steps changing public interfaces are behavior changes and must not enter a refactor.

| Approach | Example | Reason |
|---|---|---|
| Good | First rename `calcTotal` with the IDE and check serialized fields, then extract a pure function | Every step is equivalent and identifiable; an error can be reversed per step |
| Bad | Hand-rewrite the entire settlement module and call it a refactor | Equivalence cannot be proven and failures are hard to locate |
| Boundary | Extracting a method requires changing a public method's default parameter | A default parameter changes the public contract; it is a behavior change and must be split out |

## Boundary cases

- When it cannot be judged whether a technique preserves behavior equivalence, add characterization tests first or split it as a behavior change; do not default to equivalence.
- When the automated refactoring tool is unavailable, note the rollback method and checking scope; when all references cannot be checked, do not commit by hand.
