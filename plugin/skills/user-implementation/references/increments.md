# Runnable Increments

This file defines the buildable, testable, and rollbackable state after each increment lands, plus large-change step splitting and blocking handling, avoiding risks accumulating until one final explosion or intermediate commits being unrunnable for a long time and blocking review. After completion, confirm a branch cut from any commit can build immediately and run the relevant tests.

## State of each step

- An increment is not a minimal implementation: every increment must land as a complete, usable result covering error handling and necessary documentation.
- **Do not pass off a placeholder implementation or half-finished work as complete.**
- Unfinished parts with insufficient conditions must be disclosed as not-ready markers with location, reason, impact, and resolution conditions; once the conditions are met, actively resolve them, complete the implementation, and verify.
- After each step lands, the build and relevant tests must pass; the criterion is whether a branch cut from that commit can run immediately.
- Unfinished features must not break the trunk; when parallel work is truly needed, isolate it with a feature flag or an independent worktree.
- Large changes such as database migrations and framework replacements must be split into independently verifiable and rollbackable small steps.
- When a large change execution fails, roll back one step, not everything.

## Delivery and blocking

- Every increment must declare completion with a runnable result; **do not use completion percentages as delivery**.
- Blocked items must state the reason and resolution condition; the remaining increments continue.

| Approach | Example | Reason |
|---|---|---|
| Good | The migration is split into five steps — add column, backfill, verify, switch reads and writes, drop old column — and a failure of any step rolls back only that step | Each step is independently verifiable and rollbackable |
| Bad | Changing table, code, and configuration at once and waiting for the release window to switch | A mid-way failure can only be salvaged as a whole |
| Boundary | A step depends on an external backfill script not ready; mark it not-ready with the resolution condition and deliver the first two steps first | The trunk stays runnable and unfinished items are traceable |

## Boundary cases

- When it cannot be verified whether a step can roll back alone, mark "unverified" and the rollback blocking point in the delivery note; **do not assume it is rollbackable**.
- When an external dependency or environment limitation prevents an increment from being delivered completely, mark the not-ready location, reason, impact, and resolution condition; do not declare completion with a placeholder implementation.
