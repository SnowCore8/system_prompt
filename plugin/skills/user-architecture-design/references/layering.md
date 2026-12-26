# Layering and Dependency Direction

Layering separates code with different change rates, avoiding reverse dependencies and circular dependencies breaking change-rate isolation. After completion, confirm that the dependency graph is a DAG, inner layers do not reference outer layers, and pre-existing boundary violations have recorded steps.

## Dependency graph

- The dependency graph must be a DAG (directed acyclic graph): outer layers may depend on inner layers, **inner layers must not depend on outer layers**; same-layer dependencies are allowed but must not form cycles.
- Dependency direction must be verified with the project's existing build or static analysis so violations are caught before merging; when no such tool exists, verify against the import list and record it.
- Abstractions must be in inner layers and implementations in outer layers: inner layers define abstractions, outer layers provide implementations and depend on those abstractions, so inner layers depend on no volatile implementation.

## Tightening and exceptions

- New code must be placed in the correct layer from the start.
- Existing boundary-violating dependencies must first have seams set to correct the direction; **do not rewrite an entire layer at once**; pre-existing boundary violations must be tightened per recorded steps.
- Imposing four layers on a system that has one layer and never changes is over-design.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | The domain layer defines gateway abstractions; the infrastructure layer implements them | Inner layers evolve independently, unconstrained by outer layers |
| Bad | The domain layer imports a concrete SDK directly | Inner layers depend on volatile implementations; changing the SDK ripples into domain logic |
| Boundary | The dependency-graph verifier determines there is no cycle | Cycles make compilation, testing, and release block each other |

## Boundary cases

- When dependency verification tooling is missing, verify manually against the import list, record the scope, and mark the conclusion as manual verification.
- When it cannot be confirmed whether a dependency is same-layer or outer-layer, list the source and basis per the layering definition; **do not pass it by visual judgment**.
