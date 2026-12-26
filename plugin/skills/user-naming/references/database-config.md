# Database and Configuration Naming

This file defines the forms of these cross-system-visible names, avoiding inconsistent name forms between database and configuration, configuration keys drifting across environments, and log and metric fields being unaggregatable. After completion, confirm table, column, and index prefixes are distinguishable, the same configuration key keeps one name across environments, and log, event, and metric fields are searchable by a unified name.

## Database

- Table names must use plural snake_case, e.g. `order_items`.
- Column names must use singular snake_case, e.g. `created_at`, `customer_id`.
- Primary keys must use `id`, and foreign keys must use `<table-singular>_id`.
- Indexes and constraints must use distinguishable prefixes per engine and constraint type (such as `idx_`, `uq_`, `fk_`, `ck_`, `pk_`), e.g. `idx_orders_customer_id`, `uq_users_email`.

## Configuration

- Environment variables must use UPPER_SNAKE_CASE with an application prefix, e.g. `APP_DATABASE_URL`.
- Environment variables **must not contain secret values**; secrets are referenced by name and resolved at runtime.
- CLI flags must use kebab-case, e.g. `--dry-run`, `--output-format`.
- Short and long flags must correspond one-to-one and stay consistent.
- Configuration keys must use the casing matching their format.
- The same configuration key must use the same name across all environments and documentation.

## Frontend and observability

- CSS classes must use kebab-case or BEM, e.g. `order-item__price--discounted`.
- i18n keys must use dot-separated lowercase, e.g. `orders.list.empty`.
- Log, event, and metric fields must use stable snake_case.
- Event names must use the `object.action` form.
- Metric names must carry a unit suffix.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | `order_items`, `customer_id`, `idx_orders_customer_id`, `APP_DATABASE_URL`, `orders.list.empty` | Table singular/plural and prefixes are distinguishable; configuration keys keep one name across environments |
| Bad | Table `OrderItem`, foreign key `customer`, index `orders_customer_index` | Table name not plural snake_case; foreign key and index prefixes not distinguishable by type |
| Boundary | `ORDER_TIMEOUT_MS` and `order_timeout_ms` as environment variable and configuration key | Each matches its format's casing, but the same configuration still needs one name across environments |

## Boundary cases

- When the database engine convention or the configuration key's format cannot be confirmed, check existing migrations and configuration files first; when still unconfirmable, mark the assumption in the delivery; **do not apply multiple name forms at once**.
