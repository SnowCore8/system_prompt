# Test and Commit Naming

This file defines the naming of test functions, test double categories, and commit titles, avoiding test names that cannot state behavior and condition, test double names mismatching real behavior, and commit titles whose change cannot be located from type and summary. After completion, confirm test names state both behavior and condition, double names match actual behavior, and commit title types and summaries fit the controlled set and length limit.

## Tests

- Test function names must state behavior plus condition, e.g. `test_list_orders_returns_empty_for_new_user`.
- Test file naming is in `references/files.md`.
- Test doubles must be distinguished by meaning: `Fake` is a runnable replacement implementation, `Stub` returns preset values, `Mock` records and asserts calls, and `Spy` records calls.
- Test double names must match their actual behavior.

## Commits

- Commit titles must follow Conventional Commits 1.0.0.
- The type must come from the project's controlled set `<type-set>` (such as `feat`, `fix`, `docs`, `test`, etc., per project convention; when unconfigured, record the gap and ask the user to confirm; do not invent a type).
- The summary must use the imperative mood and stay within 72 characters.
- The commit body must be a separate paragraph stating the reason; **do not repeat the title**.
- Commit naming only decides wording.
- Issue-reference syntax and the "bare fix-later" judgment follow `user-comments`; this file only decides commit wording.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | `test_list_orders_returns_empty_for_new_user`, `FakeClock` | The name states behavior and condition; the double is a runnable replacement implementation |
| Bad | `test_orders`, `MockClock` that actually returns a fixed time and records no calls | States only the subject, not the condition; the double category mismatches its behavior |
| Boundary | `test_list_orders_skips_deleted_when_filter_archived` | Behavior and condition are long but complete; still a qualifying test name |

## Boundary cases

- When the project's controlled type set or issue-reference rule is unclear, check commit history and the `user-comments` convention first; when still unconfirmable, mark the assumption in the delivery; **do not invent a type**.
