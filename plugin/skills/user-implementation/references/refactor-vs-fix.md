# Fix Versus Refactor Judgment and Separation

This file defines the fix-versus-refactor criteria, separate commits, and proof requirements, avoiding disguising behavior changes as refactoring, or passing off a change with no fails-to-passes evidence as a fix. After completion, confirm the judgment conclusion is based on observable behavior, and fixes and refactors belong to different commits.

## Criteria

- Observable behavior includes API and return structures, error semantics, output, side effects, and performance characteristics.
- Any change of the above must be treated as a behavior change and does not constitute a refactor.
- Passing tests are only a necessary condition: when tests do not cover current behavior, add characterization tests to lock the status quo first.
- When judgment is still impossible after characterization tests are added, treat it as a behavior change.
- The commit type is the judgment result, not the judgment reason: judge the behavior first, then choose `refactor` or `fix`/`feat`; **do not change behavior in order to use refactor**.

## Separation discipline

- Judgment must come first: before acting, determine by the above criteria whether this change is a fix or a refactor, then choose the commit type.
- A fix must be provable: the fix commit carries a fails-before, passes-after test or reproducible steps; **what cannot be proven must not be called a fix**.
- Fixes and refactors must be committed separately; fix-then-refactor or refactor-then-fix is decided by dependency; **they must not be mixed in the same commit**.
- A refactor must not change external behavior and must keep existing tests passing; when existing tests must change because of the refactor, handle it with the safe techniques in `references/techniques.md`.
- When a refactor and a defect fix appear together, the order is decided by dependency; regardless of order, the fix must carry proof and the refactor must keep external behavior unchanged.

| Approach | Example | Reason |
|---|---|---|
| Good | "Rename variable" as a separate `refactor` commit | Only contains equivalent transformations and a single scope |
| Bad | Renaming and formatting incidentally while fixing an amount-rounding defect | Cannot distinguish which change fixed the defect |
| Boundary | The fix carries a fails-to-passes test, and a separate commit extracts duplicate branches | Proof and equivalent transformation are each rollbackable |

## Boundary cases

- When it cannot be confirmed whether a behavior is observable or changed, add characterization tests first or treat it as a behavior change, and note the pending basis in the delivery note.
- When a fails-before test or reproducible steps cannot be constructed for a fix, mark "unproven" and the blocking condition; do not call it a fix.
