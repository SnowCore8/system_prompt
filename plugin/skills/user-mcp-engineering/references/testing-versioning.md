# Testing and Versioning

This file defines contract test coverage, version declaration, deprecation windows, and rollback rehearsal, avoiding schema-implementation drift going undiscovered by tests, or breaking changes hitting callers without a compatibility conclusion. After completion, confirm contract tests cover the four scenario classes and every revision upgrade carries a compatibility conclusion.

## Contract tests

- **Contract tests must cover**: tool schema matching the implementation, parameter constraints, error paths, return structures, and concurrent calls.
- Manual smoke tests with a real client must be run: verify discovery, name matching, parameter round-trips, and error display.
- Injection samples must be included in regression: tool results containing instruction text **must not change client behavior**.

## Versioning and deprecation

- The server, tools, and schema must each carry a version.
- The compatibility policy follows the global Global Agent Behavior Constraints' "No backward compatibility by default" rule; breaking changes are implemented directly and update the callers controllable within the repository.
- When external clients cannot be synchronized, migration instructions must be provided.
- Only when the user explicitly requires compatibility with old clients, provide a deprecation window: first mark deprecated and announce, then remove.
- The server must publish supported protocol versions and capabilities in `server/discover`.
- A protocol revision upgrade must be treated as a behavior change and update the version declaration, contract tests, and the client compatibility conclusion.
- When a deprecation window is provided, deprecated tools must state the alternative and removal time in the description and error message.
- The change log must state user-visible changes.
- The rollback method (version revert or restoring old configuration) must be rehearsed before release.

| Approach | Example | Reason |
|---|---|---|
| Good | Upgrading to `<mcp-spec-revision>` updates the `server/discover` version declaration, reruns contract tests, and records the compatibility conclusion | A revision upgrade leaves evidence as a behavior change |
| Bad | Switching to the new revision directly, changing only the constant without tests or declarations | Client behavior is unpredictable when calling per the old declaration |
| Boundary | The user explicitly requires old-client compatibility; `invoice.v1_search`'s description states the alternative `invoice.search` and removal date 2027-03-01 | The deprecation window has an alternative and removal time |

## Boundary cases

- When it cannot be confirmed whether external clients can migrate in sync, confirm with the user or mark the assumption first; do not default to them being compatible with the new behavior.
- When the rollback rehearsal cannot be completed before release, mark "unrehearsed" and the blocking condition; do not claim rollback is available.
