# Cost Dimensions of a Fix

This file defines the cost dimensions and the priority order (correctness → functional completeness → maintainability → observability → stability → performance → memory usage → compatibility → rollbackability → power consumption → security), avoiding seeking only the smallest diff while correctness, stability, or security significantly worsens. After completion, confirm the fix note evaluates each dimension item by item and records the trade-off basis.

One defect often has multiple fix options; evaluate each option by the following dimensions item by item before choosing; any dimension that significantly worsens calls for a different option first; when it cannot be eliminated, choose by priority and record the trade-off. The authorization, irreversibility, confidentiality, and honesty red lines do not participate in the trade-off and are still enforced item by item.

## Correctness

- The fix must only resolve the root cause and not change existing correct behavior; behavior changes must be explained by a regression test.
- Boundary conditions (empty input, extremes, concurrency, failure injection) must be re-verified after the fix.
- The fix must not turn an error path into silent success, nor change synchronous semantics into asynchronous.

## Functional completeness

- The fix must not cut functionality for correctness: all behavior within the requirement scope must be preserved.
- When they cannot be satisfied at once, choose the option by correctness, functional completeness, and maintainability priority, record the gap and trade-off basis, and continue; only obtain user consent first when lowering the acceptance criteria or causing irreversible consequences.

## Maintainability

- The fix must follow existing patterns and naming and not open a new style.
- Special cases and workarounds must state the trigger condition and removal condition; do not leave unexplained magic values.
- The post-fix code must be explainable by a regression test; comments and commit messages must not contradict it.

## Observability

- After the fix it must be verifiable: a test, log, or metric must prove the defect no longer occurs.
- Key paths must leave observability points; log volume is constrained by the project's `<log-budget>` budget (when unconfigured, record the gap; do not add high-frequency logs).

## Stability

- The fix must not introduce a new crash surface: null pointers, division by zero, out-of-bounds, infinite loops, and infinite retries.
- Retries must carry backoff, caps, and idempotency; the fix must not turn an occasional error into a persistent retry storm.
- The fix must not introduce resource leaks: connections, handles, goroutines/threads, and timers must all have a release path.
- The fix must not break partial-failure semantics: do not change "partial success" into "all or nothing" for simplification.

## Performance

- The fix should first avoid unnecessary locking, synchronous I/O on hot paths, or turning O(1) into O(n); when synchronization or I/O genuinely must be added for correctness, record the reason, measure the impact, and state the trade-off in the delivery.
- Startup path cost must not be amplified; lazy loading must defer what can be deferred.
- Complexity changes must be recorded in the fix note; measurable performance deterioration needs a benchmark.
- Performance is governed by `user-performance`: only discuss optimization with a budget and benchmark; intuition without a benchmark does not count; boundary scenarios follow `user-performance`'s no-benchmark exception and substitute-evidence path.
- New network calls must carry timeouts, retry caps, and failure degradation; do not introduce write amplification.

## Memory usage

- The fix must not introduce unbounded caches, uncapped queues, or full loading of large collections.
- Caches must carry a cap and an eviction policy; temporary buffers are released when done.
- Memory growth and leaks must be confirmed with profiling tools, not guessed.

## Compatibility

- The compatibility policy follows the "No backward compatibility by default" rule of the Global Agent Behavior Constraints; a breaking fix must be implemented directly and callers updated.

## Rollbackability

- The fix must be a separate commit, independently revertible; when it cannot be independently reverted, the dependencies must be stated.

## Power consumption

- The fix must not introduce busy-wait polling, high-frequency timers, or resident background tasks.
- Waiting must use events, signals, or sleep instead of spinning; mobile and IoT scenarios are evaluated separately.
- The polling interval must state its basis; when the project has agreed on an interval cap, default to that cap; when not agreed, determine it by load and visibility requirements and record it.

## Security

- The fix must not expand the attack surface: new endpoints, parsing paths, external input handling, and privilege escalation must all be minimized.
- The fix must not write or print secrets; new logs must pass desensitization first.
- Introducing a dependency must complete the admission review; the fix must not obtain a pass by bypassing scans or disabling checks.
- Credentials and protected files must be handled per the Global Agent Behavior Constraints and must not be relaxed for the fix.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | The fix adds a capped cache with an eviction policy | Memory is bounded |
| Bad | The fix adds an unbounded Map cache | Memory grows continuously; the fix creates a new defect |
| Good | Retries carry exponential backoff and an idempotency key | The failure is not amplified |
| Bad | Infinite retry on failure | A retry storm amplifies the failure |
| Good | Waiting changed to event notification | No idle spinning or CPU waste |
| Bad | Busy-wait polling checking a flag | Double waste of power and CPU |
| Bad | Introducing a whole framework for one utility function | The dependency and attack surface expand |

## Boundary cases

- When benchmarks or measurement data are missing, record it as unmeasured and explain the basis; do not claim no performance or memory impact by intuition.
- The authorization, irreversibility, confidentiality, and honesty red lines do not participate in the trade-off; when a red line constrains, execute per the Global Agent Behavior Constraints and record it.
