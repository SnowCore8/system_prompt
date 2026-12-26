# Pagination and Collections

This file defines page size and sort stability, pagination style, and the filter allow list, avoiding pages skipping or repeating rows when data moves and default changes silently breaking clients. After completion, confirm that the pagination contract states page size, sorting, and tie-breaker key, and that pagination stability has test or query evidence.

## Collection boundaries

- Collections must have a maximum page size; the default sorting must be recorded in the contract and guaranteed deterministic by a unique key (the tie-breaker key, used to break sort ties); **no unbounded export may exist on the request path**.
- Pages must neither skip nor repeat, implemented with a cursor plus a unique tie-breaker key.
- Within the same version, the default page size and default sorting must stay fixed; changing either one is a behavioral break even when the schema is unchanged.

## Pagination style

- One pagination style by default per API: large or changing collections must use cursor pagination; where only small stable collections need offset pagination, record it as an exception in the contract.
- **Do not mix cursor and offset styles within the same operation.**
- Pagination must return the next cursor or link; total count is optional because it is costly; full export must be handled as a separate task, **not as one page**.

## Filtering

- Filter fields, operators, and value formats must go into an allow list, and a documented policy must apply to unknown filter conditions; **do not pass arbitrary filters through to the storage layer**.
- Index needs for hot filter and sort fields are adjudicated by `user-performance`; the index or accepted cost must be recorded in the performance or migration design record.
- The contract must record only filter and sort semantics, not storage indexes.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | Cursor plus unique tie-breaker key `ORDER BY created_at, id` | Pages do not drift when data moves |
| Bad | `OFFSET 20000 LIMIT 20` on an active table | Pages drift when rows are inserted or deleted |
| Boundary | A small stable configuration table records an offset exception in the contract | Exceptions are allowed, but must be recorded and styles must not be mixed |

## Boundary cases

- When it cannot be confirmed whether a collection is small and stable, treat it as default cursor pagination; **do not choose offset based on current data volume alone**.
- When pagination-stability tests or query output cannot be provided, mark pagination correctness as unverified.
