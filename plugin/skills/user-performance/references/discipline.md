# Optimization Discipline

This file defines the attributability, reproducibility, and rollbackability of optimization changes, avoiding one change mixing multiple factors so the benefit cannot be attributed, and claiming benefit without re-measuring or keeping an ineffective change. After completion, confirm every optimization corresponds to one explainable variable, carries re-measurement results, and was rolled back when it could not be proven better.

## Discipline

- Change one thing at a time: each change varies one factor, and re-measure immediately with the same benchmark set after the change.
- When one place only takes effect together with another, land them as a group, record the dependency, and keep attribution and rollback possible; changing several places at once makes the benefit unattributable.
- After a change, re-measure with the same benchmark set and record it; **claiming benefit without re-measuring is fabrication**.
- The pre-optimization baseline results must be kept, and the optimized result compared against the baseline.
- The retention threshold uses the old implementation as the baseline: keep it when the target metric is stably better; a marginal benefit is not a reason to roll back.
- A change that cannot be proven better must be rolled back; boundary scenarios argue retention by correctness, complexity, and maintainability, recording the unmeasurable reason and substitute evidence.
- A retained optimization must record the benefit magnitude, measurement evidence, and cost assessment; do not retain one where any other dimension significantly worsens.
- Optimization must have evidence attribution: the change must correspond to a hotspot in the profiling results; boundary scenarios may substitute code paths, complexity, or deterministic reasoning; a rewrite without supporting evidence **must not be called an optimization, and no benefit may be claimed**; unchanged behavior is treated as a refactor, and changed behavior as a behavior change.

## Judgment and boundaries

- A change involving only one logical point with everything else unchanged is judged compliant.
- Keep both the before and after numbers on file for review and rollback.
- Rollback must be done with a new `revert` commit stating the reverted commit and the reason; after rollback, rerun the benchmark and confirm the numbers return to the original baseline.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | Change the connection pool size, re-measure, and record the before/after p95; roll back when the measurement shows no benefit | Attributable and kept clean |
| Bad | Change serialization, connection pool, and index in one change, and keep the ineffective change on the grounds that it "did no harm" | The benefit source is unknown and it misleads later judgment |
| Boundary | The serialization change depends on the connection pool configuration landing first; record it as a group with the dependency and re-measure around the combination | The dependency is recorded and attribution and rollback still hold |

## Boundary cases

- When the before/after benchmark conditions are inconsistent or the sample size is not recorded, the conclusion must be marked "unverified, needs re-measurement"; when it cannot be re-measured, **do not claim benefit**.
