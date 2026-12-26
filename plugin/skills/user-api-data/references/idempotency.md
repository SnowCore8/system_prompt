# Idempotency and Retry

This file defines key scope, conflict determination, and retry determination, avoiding duplicate writes and retry storms caused by missing replay protection or rate control. After completion, confirm that every retryable write can point to its key scope, stored response, TTL, replay behavior, and retry test results.

## Idempotency contract

- The idempotency contract must state, per item, the key scope, the stored response, the TTL (time to live), and the replay behavior, and must be tested per item.
- POST or action endpoints that clients may retry must accept an `Idempotency-Key` scoped to endpoint and principal (IETF draft draft-ietf-httpapi-idempotency-key-header, not yet an RFC; scope and semantics are defined by this file).
- The same key with the same request body must replay the stored response.
- **The same key with a different request body is a conflict**; the server must reject it before the handler runs; the TTL must be recorded in the contract, not hardcoded in code.
- PUT and DELETE are idempotent by definition.
- Even if client code does not retry, gateways and users will retry; **do not assume retries do not happen**.

## Retry policy

- Retries must apply only to safe or idempotent operations, using exponential backoff with jitter, and a maximum count and total timeout must be set.
- 429 is retried per `Retry-After` only on safe or idempotent operations; non-safe, non-idempotent requests must not be retried automatically; **4xx other than 408 and 429 must not be retried**.
- 5xx is retried only on safe or idempotent operations; writes with an idempotency key are treated as idempotent operations.
- The server must make retries safe with idempotency keys and limit retry rates with 429 and `Retry-After`.
- The server must publish rate limits in response headers; **quota must not serve as a correctness mechanism**; use idempotency, reservations, or queues instead.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | `Idempotency-Key` with a stored response; same key with a different body returns a conflict | Replay is safe; conflicts are rejected before side effects |
| Bad | Documentation says "clients will not retry" with no idempotency key | Gateways and users still retry; writes duplicate |
| Boundary | Exponential backoff with jitter, respecting `Retry-After`, retrying on 408 | Distinguishes retryable from non-retryable status codes |

## Boundary cases

- When it cannot be confirmed whether clients retry a write, treat it as a retryable write and provide an idempotency contract for it.
- When TTL, key scope, or replay behavior cannot be determined, write it as a pending-confirmation item in the contract; **do not default to no replay or no expiry**.
