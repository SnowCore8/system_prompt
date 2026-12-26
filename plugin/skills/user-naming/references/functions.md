# Function and Method Naming

This file defines function name forms and role-specific suffixes, avoiding names mismatching their action, vague verbs masking responsibility, and inconsistent role suffixes leaving callers unable to distinguish factory, repository, and adapter. After completion, confirm every function name reads out an action or predicate, and its role suffix matches the responsibility it carries.

## Name forms

- Actions must use verb phrases, e.g. `sendInvoice`, `parseConfig`.
- One name must correspond to one action; `do`, `handle`, and `process` must be followed by an object.
- Predicates must use boolean adjectives, e.g. `isExpired`, `hasAccess`.
- Non-boolean values **must not use** the `isX` form.
- Callback and event handler naming must follow the language convention; when the language does not use `Async` as a habitual suffix, **do not add an `Async` suffix**.

## Role-specific suffixes

- Factories and builders must use the `createX`, `XBuilder` forms.
- Repositories must use the `XRepository` form.
- True domain services must use the `XService` form, and external integrations must use the `XAdapter`, `XGateway` forms.
- Errors must use the `XError` or `XException` form.
- Options, configuration, and results must use the `XOptions`, `XConfig`, `XResult` forms.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | `sendInvoice`, `isExpired`, `OrderRepository`, `SlackPaymentGateway` | Verb or boolean adjective is clear; role suffix matches responsibility |
| Bad | `handle`, `process`, `isCount`, `PaymentHelper` | Verb without object, `isX` on a non-boolean, suffix mismatching the role |
| Boundary | `handleOrderCancellation` | `handle` carries an object and the action is clear; an acceptable form |

## Boundary cases

- When the host language has a convention for callback or async naming, check that language's style guide first; when no convention can be found, state the assumption in the delivery; **do not import suffixes from another language**.
