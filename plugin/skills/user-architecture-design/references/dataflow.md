# Data Flow and Control Flow

This file requires all three to be explicitly visible in the code, avoiding data flow becoming unreadable and side effects hard to trace through implicit global state, reflection triggers, or one module serving as both transformer and orchestrator. After completion, confirm that data sources, destinations, and write-operation locations can be read from signatures and call sites.

## Data flow

- Data must pass between modules through parameters and return values; entry points and destinations must be readable from signatures; **do not rely on module-level or global mutable state**.
- Contracts must cross boundaries: modules must pass contract-defined value objects, **and must not pass the other side's internal entities or storage rows**.

## Control flow

- Orchestration relationships must be visible in the code through calls, callbacks, or explicit events; **do not rely on implicit registration or reflection triggers**.
- The same module serving as both data transformer and call orchestrator is insufficient cohesion and must be split.

## Side effects

- Write operations, IO, and state changes must be centralized and visible; **"a function incidentally changing state elsewhere" is a defect, not a shortcut**.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | `parse(raw) -> Order` only transforms | Inputs and outputs are visible in the signature, with no hidden side effects |
| Bad | The parse function incidentally writes the cache and sends notifications | It both transforms and orchestrates, and side effects are hard to trace |
| Boundary | Orchestration expressed through explicit calls | Control flow is readable and statically verifiable |

## Boundary cases

- When data flow and side effects cannot be confirmed from signatures or call sites, trace the actual write points and record the evidence; **do not assert the absence of side effects based on function names alone**.
