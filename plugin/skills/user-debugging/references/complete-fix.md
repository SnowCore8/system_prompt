# Complete Fix and Regression Verification

This file defines the fix scope and regression evidence requirements, avoiding a minimal patch, symptom-level patch, or placeholder implementation standing in for a root-cause fix. After completion, confirm the fails-before and passes-after evidence are both auditable.

A fix must cover the root cause and same-class trigger paths, and be proven by one regression test or reproducible steps.

## Rules

- A complete fix must cover the root cause, related boundaries, failure paths, error handling, and necessary documentation, not only make the current sample pass.
- Structural changes required to complete the fix belong to the fix plan; do not fall back to a minimal patch because the change is large.
- Do not treat a placeholder implementation or unwired branch as a usable fix; unfinished parts with insufficient conditions must be disclosed as not-ready markers with location, reason, impact, and resolution conditions, and actively resolved, completed, and verified once the conditions are met.
- Incidental refactoring, formatting, renaming, and dependency upgrades must be committed separately from the defect fix.
- The regression test must fail first and pass afterward: write a test that fails before the fix and passes after, obtain the failing result, then implement the fix, and finally obtain the passing result.
- Same-class paths: when the defect is triggered by a shared root cause, the fix must cover the remaining known trigger paths with tests or checks afterward; uncoverable ones go into tracked items with the risk stated.
- When it cannot be automated, substitute decidable reproduction steps for the test, execute once before and once after the fix, and record; probabilistic or timing defects attach the trigger condition, scheduling or load condition, and failure record, attach the random seed when random input or random scheduling is involved; skipping the failing-result step is equivalent to no proof.
- The regression test layer is governed by `user-testing-quality`; this skill does not set another default layer or priority.

## Judgments and boundaries

- Criterion: the test fails before the fix and passes after, or the same reproduction steps yield different results before and after.
- A passing result alone without a failing result means the test did not capture the defect.
- A reviewer must reject a fix diff with unrelated changes mixed in and require splitting.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | Failure first, pass second | Proves the defect existed |
| Bad | Only the post-fix passing output | Cannot prove the defect existed |
| Good | The fix covers the root cause and same-class trigger paths | The defect is truly eliminated |
| Bad | Only the current sample passes, other same-class paths still fail | The defect is not truly eliminated |
| Good | Executing once before and once after the fix and recording when it cannot be automated | The evidence is auditable |
| Bad | Only verbally stating it is verified | The evidence is not auditable |

## Boundary cases

- When the regression cannot be automated, execute the decidable reproduction steps once before and once after the fix and record; when the failing result still cannot be obtained, mark it unproven.
- Unfinished parts with insufficient conditions must be disclosed as not-ready markers with location, reason, impact, and resolution conditions; do not pass a placeholder implementation off as a complete fix.
