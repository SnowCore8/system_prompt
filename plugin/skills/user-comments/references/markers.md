# Markers

This file defines the required content and searchable form of `TODO`, `FIXME`, `HACK`, `NOTE`, and `WARNING`, avoiding markers missing content or removal conditions becoming false signals that linger long-term. After completion, confirm that every marker carries all required items and is deleted when done.

Markers make comments searchable by tools: `TODO`, `FIXME`, `HACK`, `NOTE`, and `WARNING` each have a fixed meaning and required content, and a marker missing content is a false signal.

## Rules

- `TODO` means planned work and must state the reason, the action, and the removal trigger.
- `FIXME` means a known defect and must state the reason, the wrong behavior, and the removal trigger; `HACK` means an intentional shortcut and must state the reason, the shortcut content, and the removal trigger.
- `TODO`, `FIXME`, and `HACK` must mark the owner when the project has an owner mechanism and link the issue when a ticket system exists: `// TODO(maria): v1 clients still call this shim; drop it after v2 ships (#512).`
- `NOTE` and `WARNING` mean context or hazard and must state condition, consequence, and required action in that order; a warning without a stated action cannot make the reader act.
- All markers must follow the project's spelling, uniform repo-wide; **a bare "fix later" is not a marker, it is an omission**.
- Issue references must use platform-parseable syntax: `#123`, `owner/repo#123`, or a full link.
- When the marked work is done, the marker must be deleted in the same change; a marker untouched for a long time is a false signal and must be completed or cleaned up.
- Not-ready markers must state location, reason, impact, and resolution condition in the delivery; once the condition is met they must be actively resolved, the implementation completed, and verified.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | `// TODO(maria): v1 clients still call this shim; drop it after v2 ships (#512).` | States reason, action, owner, removal trigger, and issue |
| Bad | `// TODO: fix later` | Missing reason, action, and removal trigger; also no owner or issue when a mechanism or ticket system exists |
| Good | `// WARNING: on timeout the partial batch is dropped; retry the batch.` | States condition, consequence, and action |
| Bad | `// WARNING: be careful` | Only a warning, missing condition, consequence, and action |

## Boundary cases

- When the owner, ticket number, or removal trigger cannot be determined, confirm with the user or mark it explicitly as pending confirmation; do not fabricate owners or ticket numbers.
- When the project's marker spelling is not agreed, follow the repository's existing spelling; when there is no existing usage, unify one form within the repository and record the choice.
