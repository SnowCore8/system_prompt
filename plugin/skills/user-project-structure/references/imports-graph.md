# Physical Import and Build Graph

This file defines dependency-graph recording, alias and deep-import checks, and failure output, avoiding cycles or reverse dependencies being hidden, deep imports bypassing the public surface, and validation-failure output unable to locate the violating edge. After completion, confirm the dependency graph records both runtime and development dependencies, aliases do not hide deep imports, and violating-edge output includes the edge and file location.

## Dependency graph

- Physical import and build dependencies must be drawn with modules and packages as nodes, marking cycles, reverse dependencies, cross-layer edges, and deep imports.
- Runtime and development dependencies must be recorded separately; the architectural judgment of cycles and reverse edges belongs to `user-architecture-design`, and this skill blocks edges already judged in violation.
- Dependency declarations and imports must agree: applications and packages depend only on manifest-declared packages; dev, peer, and optional dependencies are declared by purpose.

## Aliases and deep imports

- Path aliases and import rules must be included in the same check; **aliases must not hide deep imports of internal subpaths**.
- Cross-package relative paths **must not be used**; cross-module shared state must be passed through an explicit contract; **do not bypass it with global variables or shared mutable files**.

## Check output

- Validation-failure output must point out the violating edge, the files involved, and the fix; validation that cannot point out the location does not constitute verification.
- Pre-existing violations must be tightened gradually at the seam: **new code must not add violating edges**, and existing edges must be registered and eliminated by a deadline.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | The dependency graph marks `orders -> billing` as a legal cross-layer edge, and aliases map only public entries | Declarations and imports agree, and aliases do not let deep imports through |
| Bad | An `@internal` alias points to `billing/internal/price` and is not included in the import check | The path alias hides a deep import |
| Boundary | Register the pre-existing violating edge `legacy/orders -> billing/internal` and eliminate it by a deadline | Seam tightening is allowed, but new code adding edges is not |

## Boundary cases

- When the build graph or manifest is missing or inconsistent with imports, list the declaration-vs-import differences first and mark the unverified items; **do not guess dependency direction from directories**.
