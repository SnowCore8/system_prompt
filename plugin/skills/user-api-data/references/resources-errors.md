# Resource and Error Design

This file splits responsibilities between machine-readable and human-readable parts, avoiding errors leaking internal details, distorted error classification, or clients depending on unstable strings. After completion, confirm that error responses conform to RFC 9457 members and extension members, and that resource endpoints expose no storage fields.

## Resource shape

- Model operations, not storage: **do not expose ORM entities, internal join tables, or storage-layer nullability quirks directly**.
- Member endpoints and collection endpoints must return the same shape.
- PUT must replace the entire representation and be idempotent; PATCH must declare its merge semantics as RFC 7396 (JSON Merge Patch) or RFC 6902 (JSON Patch).
- Batch endpoints must define per-item partial-failure results.

## Error envelope

- HTTP error responses must adopt RFC 9457 Problem Details (media type `application/problem+json`): `type` is a stable error-document URI, `title` is a safe short explanation, `status` matches the HTTP status code, `detail` explains this instance, `instance` identifies this request.
- Project fields must be carried as extension members: the machine-readable `code` and the structured `details` list.
- Field-level details must be placed in the details list, **not in strings that clients parse**.
- Error codes must be unique and permanent, the catalog grows additively, and they are a released artifact; clients must tolerate unknown `code` values.
- Adding an error code is a compatible change; changing the meaning of or deleting an error code is not a compatible change.
- HTTP status codes carry the broad category; `title` and `detail` are for operators and end users, may change, and must not be parsed by clients.
- Validation details must point out the field path and the violated rule per item.
- **Do not place stack traces, SQL fragments, secrets, or personal data in errors**; gateway and validation failures must return the same envelope.

## Status-code determination

- **Returning an error body with 200 is unacceptable**: gateways, caches, and client libraries treat it as success.
- 429 must carry `Retry-After` and limit headers; 401 and 403 must be used per RFC 9110 §15.5.2 and §15.5.4; use 404 when existence is sensitive.

## Long-running operations and events

- Long operations must return 202 and a status resource.
- Events must be designed for at-least-once delivery, carry an ID and schema version, and have deduplication, bounded retries, and terminal-failure records or a dead letter.
- Only events that connect to external consumers or trigger irreversible actions must require signatures and a replay path.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | Stable error-code `code` plus structured `details`; messages may change independently | Clients depend on stable fields, not parsed strings |
| Bad | Error message as the only signal, `code` changed arbitrarily | Clients parse strings; a message change breaks them |
| Boundary | Internal validation failure and gateway failure share the same Problem Details envelope | Error shapes are consistent across entry points; clients need no branching |

## Boundary cases

- When it cannot be confirmed whether an error code is released or depended on by clients, treat it as released and **do not delete it or change its meaning**.
- When actual response samples or event field lists cannot be provided, mark status codes and long-running operations as unverified.
