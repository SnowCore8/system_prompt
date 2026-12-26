# File and Directory Naming

This file defines name forms and responsibility expression, avoiding import paths changing with the naming scheme, directory names being too generic and absorbing unrelated code, and migrations being unable to locate purpose by name. After completion, confirm file and directory names follow the language's casing conventions, read out their responsibility, and migrations can be ordered and understood by name.

## Name forms

- Names default to lowercase; **do not include spaces or version suffixes**; when the language requires PascalCase, follow the language convention.
- Each language must pick one casing: Python and Rust modules use snake_case, documentation uses kebab-case, and PascalCase only when the language requires it.
- Files must be named by main export or responsibility, not by layer: use `user_repository.py` rather than `db.py`, and `billing/invoice_calculator.go` rather than `helpers.go`.
- Collection directories must use plural nouns (`users/`, `orders/`), and single-feature directories must use singular nouns (`billing/`).
- Apart from boundaries already recorded by the project, **prefer avoiding** `misc/`, `common/`, and `utils/`; whether an unbounded directory is removed is decided by `user-project-structure`.

## Tests and fixed resources

- Test files must share the name of the unit under test and carry the language suffix, e.g. `user_service_test.py`, `UserServiceTest.java`, `user-service.test.ts`.
- Fixtures must live in `fixtures/` or `testdata/`, snapshots in `__snapshots__/` or `snapshots/`, and baseline files in `golden/`.
- Migration files must carry a timestamp and stay ordered, e.g. `20261114093000_add_order_status.sql`.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | `order_repository.py`, `billing/invoice_calculator.go`, `20261114093000_add_order_status.sql` | State the concept and responsibility; order and intent are visible |
| Good | `user-service.test.ts` | Matches the unit under test and the test runner convention |
| Bad | `repo2.py`, `helpers.go`, `migration.sql`, `test1.ts` | Generic names absorb unrelated code, or the unit under test and order cannot be located |
| Boundary | `user_service.py` inside the `users/` directory | A Python module under a singular feature directory still uses snake_case |

## Boundary cases

- When the language casing convention or recorded directory boundary is unclear, check project configuration and existing directories first; when still unconfirmable, mark the assumption in the delivery and request confirmation; **do not create an unowned directory**.
