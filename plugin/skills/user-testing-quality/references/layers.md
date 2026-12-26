# Test Layers and Selection

This file defines the layer order, speed budgets, and per-layer mock boundaries, avoiding paying high-layer costs for risks already exposed by lower layers, or choosing a layer without the reason that lower layers cannot cover it. After completion, confirm the layer-selection record explains why lower layers are insufficient, and per-layer durations fit the project budget.

## Layer order and selection

- Layers from cheap to expensive are: unit, component, integration, contract, end-to-end, smoke.
- Performance, property, and fuzz testing are cross-layer test types; they follow the speed budget and mock boundaries of the layer they rely on.

| Approach | Example | Reason |
|---|---|---|
| Good | Amount calculation with unit tests, cross-service settlement with contract tests, the full payment chain with end-to-end smoke | Risks already exposed by lower layers do not pay high-layer costs |
| Bad | Amount calculation with end-to-end tests, on the grounds of being "closest to reality" | Expensive layers are slow and locate poorly, yet failures are treated as integration problems |

## Speed budgets

| Layer | Single test | Whole suite |
|---|---|---|
| Unit | 100 ms | 2 minutes |
| Component | 1 second | 5 minutes |
| Integration | 5 seconds | 15 minutes |
| Contract | 1 second per interaction | 3 minutes |
| End-to-end | 60 seconds | 20 minutes |
| Smoke | N/A | 5 minutes total |

- The values in the speed-budget table are the default reference for common projects; the project adjusts them in `<speed-budget>` per hardware, language, and suite size, and adjustments must record the basis; raising a duration ceiling is treated as a relaxation and must state the reason.
- Tests exceeding the budget must first be sharded in parallel; those still exceeding move into a separate job with the reason recorded.

## Mock boundaries

| Layer | Replacement scope |
|---|---|
| Unit | Replace all I/O: clock, random, network, file system, third-party clients |
| Component | Keep real in-process collaborators; replace only third-party network |
| Integration | Target real boundaries: database, queue, cache |
| End-to-end | Never mock internally; external providers use sandboxes |

## Boundary cases

- When it cannot be judged whether a lower layer can cover a risk, add that layer's test to verify or mark the assumption first; do not choose a higher layer directly.
- When the project has no speed budget configured, adopt the default reference and note it in the delivery; when hardware limits cannot be confirmed, mark unverified.
