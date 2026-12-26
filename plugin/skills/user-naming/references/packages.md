# Package and Namespace Naming

This file defines package name forms and naming principles, avoiding layer-based naming blocking refactoring, package names violating the host ecosystem style guide, and repeated qualifiers in package names producing redundant names. After completion, confirm package names are domain-named, follow the host ecosystem style guide, and can explain a qualifier's disambiguation role when needed.

## Language forms

- Package names must follow the host ecosystem's official style guide: Java follows Google Java Style, Kotlin follows the Kotlin Coding Conventions, Python follows PEP 8, and Go follows Go Code Review Comments.
- Rust modules and crates must use snake_case.
- npm package names must be lowercase; when the organization adopts the scope convention, public packages must carry a scope, e.g. `@example/billing`.
- Crate and module names must not collide on the same path.

## Naming principles

- Packages must be named by domain, not by layer: `billing.payments` rather than `services.managers`.
- Package names must avoid stuttering: use `billing.Invoice` rather than `billing.BillingInvoice`; a qualifier that removes ambiguity is excepted.
- Public interfaces must live in named packages.
- Public entry and visibility boundaries (`internal/`, `_private`, etc.) are decided by `user-project-structure`; this file only decides package name forms.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | `com.example.billing`, `billing.payments`, `internal/parser` | Matches host-ecosystem casing; domain names survive refactoring |
| Bad | `com.example.Billing_App`, `services.managers`, `misc/parser` | Violates Java package naming, uses layer names, and the directory has no visibility contract |
| Boundary | `billing.BillingInvoice` | The qualifier repeats; keep it only when its disambiguation role can be explained |

## Boundary cases

- When the host ecosystem style guide or organization scope convention cannot be confirmed, check the repository's existing packages and configuration first; when still unconfirmable, mark the assumption in the delivery and ask the user to confirm; **do not invent a namespace**.
