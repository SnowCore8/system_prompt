# Error Handling

This file defines error classification, evidence preservation, and external mapping, avoiding lost causes, misplaced error classification, or error-swallowing catch blocks turning incidents into guesses. After completion, confirm that each module declares one error style and that client-facing errors contain no internal details and are actionable.

## Style and classification

- A module must choose one error style: exceptions for unexpected and unrecoverable situations, error values or result values for expected domain outcomes; do not mix styles in one API, and declare the chosen style on the public interface surface.
- Errors must be divided into two classes and declared on the module's public interface surface: domain errors are expected business failures handled by the caller; system errors are unexpected runtime failures handled by the responder.

## Catching and wrapping

- Catch only to handle, add context, or convert the result; empty catch, log-then-reraise at every layer, and mapping every failure to one generic error all break the evidence chain.
- When adding context, preserve the cause: `raise InvoiceSyncError(...) from exc`, `fmt.Errorf("sync: %w", err)`; wrap in a way that does not lose the stack.

## Public boundary

- Internal errors must be mapped to public error codes at the API edge, leaking no stack, SQL, internal hostnames, or exception class names to clients; the error-code catalog is adjudicated by the contract of `user-api-data`.
- Error messages must be actionable: state what failed, what can be done next, and the correlation ID; on startup failure, name the blocking key or dependency.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | `raise InvoiceSyncError("sync failed") from exc` | Preserves the original cause and stack; upper layers can trace it |
| Bad | `except Exception: log.error(...); raise` | Logs then reraises; lower layers log repeatedly and context weakens |
| Boundary | The domain error `CouponExpired` is returned to the caller; system errors return 500 with an error code | Classification is declared on the interface surface and maps to different handling paths |

## Boundary cases

- When it cannot be confirmed whether a failure is an expected business outcome, treat it as a system error, preserve the original cause, and mark it pending classification.
- When it cannot be confirmed whether an error is client-facing, treat it per the public boundary; **do not expose internal details**.
