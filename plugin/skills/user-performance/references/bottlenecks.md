# Common Bottlenecks

This file classifies five performance bottleneck types — N+1 queries, excess IO, lock contention, memory allocation, and algorithmic complexity — avoiding misclassification sending the optimization off course, and handling concurrency-semantic problems as performance problems. After completion, confirm the bottleneck category was confirmed by the criteria before the fix with the matching evidence attached, and the symptom after the fix matches the corresponding acceptance.

## Bottleneck categories

- N+1 queries: querying one row at a time inside a loop, splitting one queryable fetch into many round trips; fix with batch queries, joins, or prefetching, bringing the round-trip count down to a constant.
- Excess IO: repeatedly reading the same data, reading far more than needed, or synchronous network or disk access on the hot path; fix with deduplication, on-demand fetching, asynchronization, or caching.
- Lock contention: multiple threads fighting over the same lock, serializing a parallelizable path; this skill locates and optimizes the performance problem, and semantic correctness belongs to `user-concurrency`.
- Memory allocation: frequent allocation on the hot path triggering GC pressure; fix with buffer reuse, fewer temporary objects, or switching to stack structures.
- Algorithmic complexity: judge scalability with complexity analysis; O(n²) suddenly collapses at some data scale; fix by replacing the algorithm or data structure.

## Judgment and boundaries

- Classification criteria: a query call inside a loop body whose count grows with the data volume is N+1; the same data read multiple times in a short period is excess IO; low CPU usage, insufficient throughput, and a high lock-wait share is lock contention; profiling showing allocations concentrated on the hot path is an allocation problem.
- This dimension **must not change the concurrency structure**; when lock granularity or the model must change, hand it over to `user-concurrency`.

## Symptoms and fixes

| Bottleneck | Symptom | Typical fix |
|---|---|---|
| N+1 query | Latency grows linearly with record count | Batch query, join, prefetch |
| Excess IO | The same data read repeatedly | Deduplicate, fetch on demand, cache |
| Lock contention | CPU not high but throughput insufficient | Locate the contention point and optimize |
| Memory allocation | Frequent GC pauses | Reuse buffers, reduce temporary objects |
| Algorithmic complexity | Latency spikes as data grows | Replace the algorithm or data structure |

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | A loop runs `SELECT * FROM orders WHERE user_id = ?` one row at a time, count growing with users; classified as N+1 | Matches the criterion of a query inside a loop whose count grows with data |
| Bad | Low CPU and insufficient throughput, yet switching straight to batch queries without checking the lock-wait share | Not confirmed by the lock-contention criterion; the fix direction is off |
| Boundary | Profiling shows 70% of allocations concentrated on the hot path; classified as memory allocation and buffers are reused | There is profiling allocation evidence, and the fix matches the hotspot |

## Boundary cases

- When profiling data or the lock-wait share is missing, record the diagnostic hypothesis and keep collecting evidence; when still unclassifiable, mark unconfirmed in the delivery; **do not apply a fix directly from the symptom alone**.
