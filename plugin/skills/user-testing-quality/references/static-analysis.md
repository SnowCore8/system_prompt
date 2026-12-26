# Static Analysis

## Severity and baseline

- The purpose of severity levels is to make CI fail only at levels the team actually handles.
- Graded enforcement: errors must fail, warnings tighten gradually, hints do not block.
- Existing violations must establish a baseline; the baseline count **only shrinks, never grows**.
- A zero-new-violations check must prevent new violations.
- Fixing existing violations must lower the baseline in sync.

| Approach | Example | Reason |
|---|---|---|
| Good | Errors block merge; warnings zero-new; the existing 42 warnings get a baseline, dropping one per fix | The baseline tightens gradually and rules stay enforceable |
| Bad | Turning all warnings into errors at once; the team is forced to comment out and disable rules | Going all at once turns rules into decoration |

## Dependency checks

- Secret hits and critical or high vulnerabilities must block merge.
- Other vulnerabilities must be fixed by the deadline; see [thresholds.md](thresholds.md) for deadlines.
- New direct dependencies must enter blocking-level review.
- When the project has an owner mechanism, dependency-check records must carry an owner.

## Boundary cases

- When it cannot be judged whether a warning is a new violation, go back to the baseline count and commit diff to check, and mark the assumption; do not default to exempting it.
- When the baseline file or check configuration cannot be read, mark "unverified" and fix the configuration first; do not skip the check and merge.
