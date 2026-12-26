# Logging Policy

This file defines logging so it can support production location, preventing misplaced levels, duplicate logging, or sensitive fields entering logs, avoiding production incidents being located only by guesswork. After completion, confirm that every log line sits at the boundary that decides the outcome, the level corresponds to the actor, and samples contain no secrets.

## Placement and levels

- Log an event once at the boundary that decides the outcome; do not log again when a lower layer returns an error; duplicate log lines amplify log volume and blur first occurrence.
- Use levels that state who must act: ERROR means someone must act, WARN means a handled degradation, INFO means lifecycle and business events, DEBUG stays off in production.
- Level belongs to the outcome, not the exception type: the same timeout must log WARN when retried and ERROR when retries are exhausted and the request ends.

## Fields and masking

- Structured logs must carry base fields `timestamp`, `level`, `event`; `service`, `trace_id`, `error_code` must be filled when the corresponding context exists; variable data must go into fields, not the event string.
- Do not log secrets, tokens, Authorization headers, full request or response bodies, or unmasked personal data; log identifiers or masked values instead.
- Caller cancellation and deadlines are expected situations; do not log ERROR for them; library code must return errors and let the caller decide what to log.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | Retry timeout logs WARN, exhausted retries ending the request log ERROR, both with `trace_id` | Level reflects outcome and actor; correlation is traceable |
| Bad | Lower layer and caller each log the same error, and the request body is written into `message` | Duplicate logging and sensitive-content leakage |
| Boundary | User cancellation logs only INFO and returns an error | Expected situations do not trigger alerts |

## Boundary cases

- When it cannot be confirmed which layer decides the outcome of a log line, trace the call chain and mark the logging location; **do not log once at every layer**.
- When it cannot be confirmed whether a field contains personal data, treat it as sensitive and mask or omit it, marking it pending confirmation.
