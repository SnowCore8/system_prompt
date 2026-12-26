# Schema Migration

This file defines the migration sequence, expand-contract, backfill, constraint ordering, and recovery readiness, avoiding online migrations blocking writes, constraints applied before cleaning causing failures, or old-structure removal causing irreversible data loss. After completion, confirm that the migration review can point to lock estimates, batch progress, recovery points, and consent records.

## Migration sequence

- Migrations must stay ordered and immutable: migrations live in the repository and are applied in order by the same tool; **a migration applied in any environment must not be edited**; corrections are made as a new migration.
- **Migrations of multi-replica services must not run at application startup**: rolling deployments multiply lock attempts by the replica count.
- On single-machine or embedded storage without a separate deployment step, a migration may run once at startup holding a lock.
- Reverse migrations are a last resort, not part of the plan; prefer forward fixes.
- Changes that cannot be completed within the support window must be split.

## Expand-contract

- Expand-contract means first adding new structures and dual-writing, backfilling and verifying, switching reads, and then removing old structures after the deprecation window; **by default change directly and remove old structures per the global "No backward compatibility by default" rule**.
- Only when the user explicitly requests backward compatibility, use expand-contract per the global "No backward compatibility by default" rule for every change visible to old code.
- When expand-contract is used, every step up to the read switch must be independently deployable and rollback-able by code.
- **The final removal is irreversible** and must go through a verified backup or point-in-time recovery point and a per-instance explicit consent record.

## Backfill

- Backfill must run in restartable, observable batches: use keyset ranges instead of OFFSET windows, commit per batch, make updates idempotent (e.g., `WHERE new_column IS NULL`), throttle by rows per second, and record the last processed key.

## Locks and constraints

- Estimate locks per the engine in use before executing DDL: state what locks will be taken and what they block; set lock and statement timeouts when the engine supports them.
- Migrations must run as a separate deployment step during business low-traffic hours; when no separate deployment step exists, follow the startup-migration exception of "Migration sequence", observing lock waits and replication lag during the period.
- Schedule constraints only after the data is clean: adding NOT NULL must first backfill and verify non-null; adding a unique constraint must first build a unique index, then add the constraint, avoiding long table locks.
- When the engine supports it, add CHECK and foreign keys with `NOT VALID`, then `VALIDATE CONSTRAINT` separately; when not supported, handle per the engine's offline or rebuild approach.
- A unique index is the only reliable duplicate check under concurrent writers; application-layer check-then-insert races and fails.
- **Adding a constraint before backfill makes old data an immediate production failure when old code writes.**
- **Adding a unique constraint to dirty data leaves a half-applied migration.**

## Destructive changes

- Destructive changes must be treated as production changes: per-instance explicit consent is required, with a consumer list, backup or point-in-time recovery check, a dry run with counts, and post-change verification queries.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | Add a nullable column, backfill in batches, set `NOT NULL` after verification | Old-code writes are unaffected; constraints take effect only after data is clean |
| Bad | Add `tenant_id NOT NULL` in one migration | Existing rows fail, and the table is locked or rewritten |
| Boundary | When the user explicitly requests backward compatibility, dual-write the new column and remove the old column later | Expand-contract is used only when compatibility is explicitly requested; leave a recovery point before removal |

## Boundary cases

- When the engine's lock behavior or support for `NOT VALID` and concurrent index building cannot be confirmed, record the assumption and mark that engine path as unverified.
- When it cannot be confirmed whether the user requests backward compatibility, treat it as a direct change per the global "No backward compatibility by default" rule and mark the assumption in the delivery.
- When a backup point or per-instance explicit consent cannot be confirmed as ready, **do not execute destructive changes**.
