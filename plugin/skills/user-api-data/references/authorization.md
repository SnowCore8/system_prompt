# Authorization Boundaries

This file defines where authorization lands, existence policy, and versioning of authorization changes, avoiding object-level data being read across boundaries through missing checks, forged ownership, or existence leakage. After completion, confirm that every protected operation can point to the object-level check location, test cases, and a consistent 401/403/404 policy.

## Authentication and authorization placement

- Authentication confirms the requester's identity; authorization decides which objects that identity may access; both must be decided by the server on every request.
- Use edge authentication and resource-side authorization: every operation must state the principal, tenant, and object it checks.
- Tenant and owner must come from a verified token, **not from the request body or query parameters**.
- Internal endpoints and management endpoints must be checked with the same policy as public endpoints; **a debug-bypass endpoint is a public endpoint under a new name**.
- Token scopes must be narrow, covering only the minimum permissions the operation requires.
- Internal operations must call service endpoints directly with a narrow-scope token, not through the public gateway.
- Object-level authorization must be decided server-side on every request against the concrete object and tenant; hiding content on desktop or in the UI is not an authorization basis.

## Existence policy

- 401 and 403 must be determined per RFC 9110 §15.5.2 and §15.5.4; return 404 when resource existence itself is sensitive.
- 401, 403, and 404 must follow one documented existence policy so clients can tell to re-authenticate, stop, or hide existence.
- Authorization changes are contract changes and must follow the same versioning and deprecation path.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | Object-level authorization; tenant from the access token | Object IDs are enumerable; only per-object checks cover it |
| Bad | Check per route; tenant from a query parameter | A missing route or a forged parameter grants access |
| Boundary | Existence-sensitive resources return 404 for both unauthorized and nonexistent | Hidden existence must be documented by a unified policy |

## Boundary cases

- When object ownership or token origin cannot be confirmed, deny access and record the reason; **do not supplement ownership from request parameters**.
- When the principal, tenant, and object an operation checks cannot be stated, treat it as missing object-level authorization and mark it unverified.
