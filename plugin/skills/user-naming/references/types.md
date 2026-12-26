# Type and Interface Naming

This file defines the name forms and suffixes of these types, avoiding type names blurring between boundary and domain, interface prefixes polluting other languages, and constraints such as nullability being written repeatedly into names. After completion, confirm type names use singular noun phrases, suffixes only express role or boundary, and constraints are expressed by the type system rather than the name.

## Name forms

- Classes, structs, records, and type aliases must use singular noun phrases, e.g. `Invoice`, `OrderItem`, `UserId`.
- Interfaces must name a capability or role, e.g. `Readable`, `UserStore`, `PaymentGateway`.
- The I prefix is only for C# and languages whose conventions require it; **do not bring it into Python, Go, or Rust**.
- Abstract base classes must use a meaningful role; **do not use the default `Base`**: use `Repository` or `Storage` rather than `BaseRepository`.
- Generic parameters must be short and conventional, e.g. `T`, `TKey`, `TValue`; use descriptive names when the role is not obvious.

## Boundary types and suffixes

- DTOs are boundary types and must use names like `InvoiceDto`, `CreateOrderRequest`, `OrderResponse`.
- Domain types **must not carry a `Dto` suffix**.
- Implementation names **must not use an `Impl` suffix**; use a technology or role instead, e.g. `SqlUserRepository`, `InMemoryUserRepository`.
- Type names **must not encode nullability or optionality**; the type system expresses it.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | `Invoice`, `OrderItem`, `SqlUserRepository`, `CreateOrderRequest` | Singular nouns express domain and role; boundary types are explicitly marked |
| Bad | `Invoices`, `IUserStore` (Python), `UserRepositoryImpl`, `MaybeInvoice` | Plural, cross-language I prefix, `Impl` suffix, name encodes nullability |
| Boundary | `IUserStore` in a C# project | The I prefix is allowed only when that language's convention requires it |

## Boundary cases

- When it cannot be determined whether a symbol is a domain type or a boundary type, check the module hierarchy and public surface first; when still unconfirmable, mark the assumption in the delivery and ask the user to confirm; **do not add a `Dto` suffix by default**.
