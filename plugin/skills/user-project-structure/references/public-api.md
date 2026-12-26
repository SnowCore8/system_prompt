# Public Entries and Internal Visibility

This file defines the boundary between the public surface and internal implementation, avoiding internal implementation being deeply imported, full barrels exposing unstable structure, and public-surface changes going ungraded for breaking changes. After completion, confirm every package's export list contains only stable APIs and changes are graded for breaking changes.

## Public entries

- Every package must declare an entry or export list, exposing only stable APIs; internal types, entities, and storage details **must not cross the boundary**.
- Executable entry files only assemble: parse arguments, load configuration, build dependencies, and invoke the application; **business rules must not enter entries**; a package's public export file exports only stable APIs.
- **Do not use a full barrel re-exporting internal structure as the public surface**; internal subpaths must be blocked by naming or build rules.

## Shared code

- Shared packages must carry only stable contracts and generic mechanisms, and have an owner; **do not pile orchestration of multiple modules into the shared directory**.
- Code used by two modules must have its dependency direction clarified per `user-architecture-design`'s decision; **do not have each side copy it or stuff it into the shared layer**.

## Versions and contracts

- Public API changes must be graded for breaking changes and go through the release process; internal refactoring does not change the public surface and needs no outward announcement.
- Public entries must stay consistent with documentation and examples; documentation referencing an unexported symbol is treated as a boundary leak.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | `billing/index.ts` exports only `Invoice` and `createInvoice`, and `internal/` is blocked by build rules | The public surface contains only stable APIs |
| Bad | `billing/index.ts` re-exports all of `internal/` as a barrel | A full barrel exposes unstable internal structure |
| Boundary | `internal/price.ts` is referenced only by `billing/index.ts` and not exported from the entry | An internal subpath may exist, but it must not cross the public surface |

## Boundary cases

- When it cannot be confirmed whether a symbol is published or a contract is stable, check version records and consumer documentation first; when still unconfirmable, mark the assumption and treat it as a stable API; **do not export or publish externally without grading**.
