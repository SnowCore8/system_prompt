# Error Semantics

This file defines structured errors, failure paths, and log redaction, avoiding callers unable to handle failures by category, deciding on guessed defaults, or error messages leaking internal details. After completion, confirm every failure returns a stable error code and caller-actionable information, and diagnostic details stay only in logs.

## Structured errors

- **Failure must return a structured error**: a stable error code, a one-sentence caller-facing message, and optional structured data.
- Error codes must be grouped by category (parameter, state, permission, unavailable); **do not expose internal exception types**.
- Partial completion must report what completed and what did not; **do not return a success result masking failure**; faking success leaves the caller unable to handle it correctly.

## Failure paths and logs

- When information is insufficient, the missing field must be returned; **do not guess defaults**; guessing defaults makes the caller decide on wrong data.
- When permission is insufficient, state what permission is needed; **do not silently return an empty result**.
- Error messages are written for the caller and must not contain stack traces, internal paths, hostnames, or credentials; diagnostic details go to server logs with a correlation identifier; leaking internal details expands the attack surface.
- Tools must state failure paths per their actual dependencies: wrong parameter, wrong state, and — when there genuinely is an external dependency or timeout constraint — what dependency-unavailable and timeout return respectively.
- Logs must not record secrets and personal information from requests; when auditing requires it, record only a redacted summary.

| Approach | Example | Reason |
|---|---|---|
| Good | `{"error":{"code":"PARAM_MISSING","message":"Missing field repo","details":{"field":"repo"}}}` | The code is categorizable, the message readable, and the missing field explicit |
| Bad | `{"error":"TypeError: Cannot read properties of undefined at /srv/app/index.js:88"}` | Exposes internal exception and path; the caller cannot handle it by category |
| Boundary | Batch-deleting 15 items, 12 succeed and 3 lack permission; return `PARTIAL_FAILURE` and list item by item | Partial completion reported truthfully, without faking overall success |

## Boundary cases

- When it cannot be determined whether a failure is a parameter, state, or permission category, check the input and server state first and mark the assumption; do not dump it into an "unavailable" fallback.
- When it cannot be confirmed whether error details contain sensitive information, treat them as containing sensitive information and redact; **do not return the raw exception to the caller**.
