# Cache and Index Trade-offs

This file defines the introduction, invalidation, and cost judgment of caches and indexes, avoiding a cache without an invalidation strategy becoming a source of data errors, and adding indexes for unproven-benefit columns and amplifying write cost. After completion, confirm every cache has an invalidation answer and a hit-rate basis, and every index corresponds to a real query with a write-cost trade-off.

## Trade-off rules

- Before introducing a cache, define the invalidation and consistency strategy first: when it is invalidated, by whom, how large the inconsistency window is, and whether it is acceptable; **a cache without an invalidation strategy is a source of data errors**.
- Before introducing a cache, answer the hit rate and invalidation cost with measurement, existing logs, or access characteristics; a new path that cannot be estimated must have the assumption marked and post-launch observation set up.
- A cache with a low hit rate, frequent invalidation, or an oversized key space costs more than it benefits; **do not keep it**.
- Indexes must be added per query with the write cost weighed: each index corresponds to one real query; index foreign keys, hot filters, and joins; for composite columns, equality first, then range.
- Caches and performance-only non-unique indexes do not change correctness: after clearing the cache or deleting a performance-only non-unique index, the system must still be correct, just slower.
- Unique indexes or indexes carrying unique constraints are treated as correctness constraints; **a system whose correctness depends on a cache's existence goes wrong as soon as it is invalidated**.

## Judgment and boundaries

- Criterion: any cache can state its invalidation trigger condition and inconsistency bound; any index corresponds to a real query with write amplification weighed.
- Index schema constraints, migration, and lock impact belong to `user-api-data`; this skill only judges whether an index is worth adding.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | The cache has a TTL and is invalidated by events; indexes are added per query with write cost weighed | Invalidation and cost are explainable |
| Bad | Adding a cache first and dealing with invalidation later; indexing every column just in case | The cache becomes a data-error source, write amplification with unproven benefit |
| Boundary | A new path has no historical hit rate; mark the assumption "hit rate ≥ 70% (to be observed)" and set up post-launch observation | An allowed estimation path; keep observing and re-check |

## Boundary cases

- With no hit-rate history or access logs, estimate with the assumption marked and set up post-launch observation; when the hit rate cannot be estimated, do not treat the cache as the default plan; **do not default to a cache always being faster than none**.
