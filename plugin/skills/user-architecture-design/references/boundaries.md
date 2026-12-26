# Module and Component Boundaries

This file defines module-splitting criteria, coupling types, and interface minimization, avoiding wrong boundaries letting one change ripple through multiple unrelated modules or modules directly reading each other's internal structure. After completion, confirm that every module has a single reason to change and interacts only through public entry points.

## Reasons to change

- A module must have only one reason to change; the criterion is that when the same module always changes for two different reasons, the boundary is drawn wrong and must be split.
- Everything inside a module must serve the same reason; any two elements inside a module that do not change for the same reason indicate insufficient cohesion.
- When one component carries multiple responsibilities, splitting takes precedence over merging.

## Coupling and interfaces

- Modules must interact only through minimal interfaces; prefer data coupling and interface coupling, **and prohibit directly reading the other side's internal structure**.
- An interface must expose only the entry points callers actually need; **internal types, entities, and storage details must not cross the boundary**.
- If removing any method from an interface leaves no in-repository caller or published-contract basis, that method is overly broad and must be removed.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | `Billing` contains only pricing and invoicing | One reason to change; the change boundary is clear |
| Bad | `Account` contains profile, orders, and billing at once | Three reasons pulling on each other |
| Boundary | Modules pass only contract value objects and abstractions | Internal entities are not passed, so migration does not affect both sides |

## Boundary cases

- When it cannot be confirmed whether a method's callers are in the repository or in a published contract, search imports and call sites; when still unconfirmable, treat the interface as overly broad and mark the evidence scope.
