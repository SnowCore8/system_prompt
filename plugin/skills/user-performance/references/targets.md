# Performance Targets and Budgets

This file defines target thresholds and definitions, avoiding optimization without a stopping condition, incomparable metric definitions, and provisional assumptions passed off as project commitments. After completion, confirm a target with thresholds and definitions, or a provisional target with the assumption marked, exists before optimization starts, and achievement has written evidence.

## Targets and budgets

- A target or provisional target must be set before optimizing: thresholds and definitions (such as p95 latency ≤ 100ms, ≥ 1000 requests per second) come from project commitments or SLOs; when there is no target, establish a benchmark first and propose a provisional target with the assumption marked.
- Targets and budgets must state their definitions: specify p50/p95/p99, average or peak, steady state or burst; different definitions of the same metric are not comparable; memory budgets state peak resident or total allocation.
- Budgets constrain resources, not correctness: fixing correctness problems takes precedence over performance.
- By default, optimization targets are limited to paths missing the target; exceptions for qualifying paths only when the user explicitly requests them.

## Judgment and boundaries

- Provisional targets must have the assumption marked and do not constitute project commitments.
- Request confirmation only when the target would change scope, budget, or acceptance criteria and cannot be inferred from context.
- "Faster" and "should not be too slow" do not constitute targets; an unmeasurable threshold does not constitute a budget.
- Exception implementations must keep the benchmark, an expected-benefit statement, and the rollback method.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | Optimize only after stating "p95 login latency ≤ 200ms"; the memory budget is stated as "peak resident ≤ 512MB" | There is a stopping condition and it is measurable |
| Bad | Starting code changes with "make login a bit faster"; writing only "memory should not be too high" | It cannot be judged when to stop or whether the target is met |
| Boundary | With no project SLO, establish a benchmark first and propose "p95 ≤ 250ms (provisional assumption)" | A provisional target with the assumption marked; do not pass it off as a commitment |

## Boundary cases

- When project commitments, SLOs, or budgets cannot be confirmed from context, propose a provisional target with the assumption marked first or confirm with the user; **do not default to executing under the loosest interpretation**.
