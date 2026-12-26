# Structure Checks and Changes

This file defines the existence of checks, blocking behavior, adjustment steps, and projection sync, avoiding directory conventions failing fast for lack of checks, structural adjustment mixing with behavior modification, and projections diverging from directories. After completion, confirm every package or module has a blocking check, an adjustment redraws one class of boundary at a time, and projections and directories are updated in sync.

## Structure checks

- Every package or module must have at least one check: import check, build-graph validation, or package export validation; path aliases must be included in the same check.
- Checks must run before merge and block on failure; the check command is `<structure-check-command>` (when unconfigured, record the gap and check manually against the import manifest; do not claim automated checks pass); exceptions must state the owner, scope, and expiry condition, and expire automatically.
- Quality thresholds and CI wiring belong to `user-testing-quality`; this skill defines the judgment of violating edges.

## Structural adjustment

- One change may move or redraw only one class of boundary; moving files must update imports, tests, and documentation in sync, keeping the build passing.
- Large-scale moves must proceed in small steps, each independently rollbackable; they must be committed separately from behavior modifications.
- Boundary, layering, or dependency-direction decisions must be written into an ADR per `user-architecture-design`; other structural decisions must record the reason, owner, and review point per project convention; package descriptions only supplement implementation details; when a boundary changes, sync the project's adopted owner mapping and the pipelines depending on it.

## Platform projections

- Owner mappings and pipeline path filtering are projections of the structure, not the boundary itself; **do not replace import checks with path filtering**.
- When adding or moving a package, update the project's adopted owner mapping in the same change; a projection diverging from the directory is treated as a defect.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | Every package has an import check; failure output gives the `orders -> billing/internal` edge, files, and fix; exceptions state the owner and expiry condition | Locatable, blocking, and exceptions can exit |
| Bad | Replacing import checks with `CODEOWNERS` path approval, or an exception has no expiry condition | Path projection does not block violating edges, and exceptions take effect permanently |
| Boundary | Before new boundary rules exist, the existing build-graph check blocks known violating edges, and the refined rules are registered as pending build items marked unverified | The transition period still has executable blocking, without relying on manual review |

## Boundary cases

- When check rules or project tooling do not yet support a boundary, register it as a pending build item and mark it unverified; **do not replace an executable check with a review convention**.
