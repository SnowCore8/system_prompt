# Testability Design

Avoid dependencies hidden in global state or premature abstraction making unit tests and seam-replacement tests unable to run repeatedly without a real environment. After completion, confirm that tests pass repeatedly in an environment without network, without a real clock, and without randomness.

## Seams

- For dependencies that need to be replaced or isolated, the seam must be visible by design: constructor injection, parameter passing, or an explicit factory; **never hidden in global state**.
- Interface fields and error shapes are defined by `user-api-data`; this file adjudicates only the seam's location and direction.

## When to abstract

- Write concrete implementations by default; introduce abstraction only when a second real usage scenario or an explicit testing or replacement need appears.
- **Do not pay the cost of generality with no users yet**; test seams and external-dependency injection are exempt from this.

## Side-effect isolation

- Unit tests and seam-replacement tests must run repeatedly in an environment without network, without a real clock, and without randomness.
- Integration and end-to-end tests must use real boundaries or sandboxes per the layers of `user-testing-quality`.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | The time source is injected through a parameter; tests pass a fixed value | Results are reproducible |
| Bad | Calling the system clock directly | Results depend on the run moment and are not reproducible |
| Boundary | Extract an interface when there is only one implementation but a test-stub need exists | Test need is an allowed case for introducing abstraction |

## Boundary cases

- When it cannot be confirmed whether a second usage scenario or test need exists, keep the concrete implementation and mark the assumption; **do not abstract preemptively**.
- When run output without a real environment cannot be provided, treat it as unverified.
