# Deprecation Notices

This file defines the syntax of deprecation markers and how to state the replacement, avoiding callers depending on an interface that is about to be deleted without a replacement or removal version. After completion, confirm that deprecation notices with replacement and removal version are given only when backward compatibility is explicitly required.

**No backward compatibility by default**: this policy follows the "No backward compatibility by default" rule of the Global Agent Behavior Constraints; this file only defines the deprecation marker syntax, replacement, and removal version wording for when the user explicitly requires backward compatibility, so callers complete the switch before removal happens.

## Rules

- When the user explicitly requires backward compatibility, use the language's own deprecation mechanism and state the replacement and the removal version in the notice: `@deprecated Use create_invoice; removed in v3.0.`
- The replacement must be actionable; a notice with only `@deprecated` and no replacement leaves callers with no way forward.
- Deprecation notices must be announced with the release notes.
- After the old interface is removed, the corresponding deprecation notice must be deleted; **do not keep a permanent `legacy_` prefix**.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | `@deprecated Use create_invoice; removed in v3.0.` | Gives an actionable replacement and removal version |
| Bad | Only `@deprecated` | Callers lack a migration path |
| Bad | `legacy_parse` kept in the code permanently | A reachable removal version did not delete the old interface |

## Boundary cases

- When it is unclear whether the user requires backward compatibility, follow the global "No backward compatibility by default" rule and delete directly with callers updated, marking the assumption in the delivery; if the user confirms backward compatibility is required, switch to a deprecation notice and do not delete, and do not add deprecation notices on your own while the compatibility requirement is unconfirmed.
- When the removal version cannot be determined, confirm the version window with the user; do not leave an empty removal version.
