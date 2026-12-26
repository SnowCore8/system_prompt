# Data Retention

This file defines the field-level inventory, deletion propagation, soft delete, and copy management, avoiding retention periods and deletion promises being invalidated by data living long in uncovered copies. After completion, confirm that every data category maps to an inventory entry, a retention period, and per-copy verification output.

## Categories and inventory

- Apply the data inventory at field level: map each category to the tables, collections, and fields carrying it, recorded in schema metadata or a data dictionary; derived fields must inherit the strictest category of their inputs.
- Every dataset must record its inherited period, the timer trigger conditions, and the disposition method; when cross-team collaboration is needed, the owner must be recorded.
- **Do not default to permanent retention.**

## Deletion path

- Deletion must be a path traversing every copy, not a single DELETE statement: primary storage must propagate to search indexes, caches, analytics tables, event streams, logs, and exports.
- Deletion jobs must be idempotent, with retries and review records, and verified by counts or queries in the stores.
- **A deletion endpoint that empties the primary table while multiple copies still exist is a compliance defect.**
- **Flag-only deletion keeps data living permanently under another name.**

## Soft delete and backups

- Soft delete or hard delete must be explicitly chosen and the corresponding obligations fulfilled: soft delete is retention, not deletion; every read must filter it, and a dated cleanup job must exist.
- **Do not describe soft delete as erased.**
- Backups must be managed as copies with their own retention and restore behavior: the erasure process must state the backup expiry date, **and must not claim immediate removal**.
- When backup retention is longer than the inventory period, a recorded reason and compensating controls are required.
- Cold storage and archives change cost only, not obligations: access control, encryption, retention, deletion, and review must still apply.

## Copy management

- Logs, analytics, and exports must be managed as data copies: logs must be sanitized at write time; exports must carry an expiry time, access logs, and a deletion path.
- Every copy must have an explicit deletion mechanism; when cross-team collaboration is needed, an owner must be designated.
- **Do not put production data into test or development environments**: use synthetic data only; test fixtures must not contain real persons or secrets.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | `deleted_at` field plus cleanup job and read filtering | Soft delete has expiry cleanup, so data does not live permanently |
| Bad | Deletion flag only, no cleanup job | Rows and their personal data live permanently |
| Boundary | Backup erased by a separate job after backup retention expires, with the period stated with the deletion request | Backups are independent copies; deletion promises must state the expiry window |

## Boundary cases

- When the fields or retention period for a category cannot be confirmed, mark it as uncovered and add it to the pending-confirmation list; **do not default to permanent retention or to deleted**.
- When per-copy deletion verification output cannot be provided, mark the deletion conclusion as unverified; do not claim the data is erased.
