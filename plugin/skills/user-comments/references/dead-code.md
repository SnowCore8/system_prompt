# Commented-Out Code

This file defines how to handle commented-out code and temporary disables, avoiding dead code rotting with the source, masking deprecated APIs, disturbing search, or carrying secrets or personal information into release artifacts. After completion, confirm the diff contains no undated commented code.

Commented-out code does not participate in compilation, yet it rots with the source, masks deprecated APIs, and disturbs search; version control already keeps the history, and comments are not an archive.

## Rules

- Commented-out code must be deleted; the history is kept by version control.
- A temporary disable must state the reason and the expiry date; when an owner mechanism exists it must mark the owner or the responsible maintainer, when a ticket system exists it must link the ticket; after expiry it must be restored or deleted.
- Commented-out debug output must be deleted; when debug information is needed use a logger with configurable levels.
- Comments ship with the source, generated documentation, debug symbols, and the package; handling of credentials, personal information, and internal addresses follows the Global Agent Behavior Constraints.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | Delete the old implementation and reference the commit record in the commit message | History stays traceable and the source stays clean |
| Bad | Keep the old implementation as one big comment block | Dead code masks deprecated APIs and disturbs search |
| Good | A temporary disable states the reason and expiry date, and links the ticket when one exists | Expiry makes restore-or-delete decidable |
| Bad | An undated commented disable | Expiry cannot decide restore or delete |

## Boundary cases

- When unable to judge whether commented-out code is a temporary disable, treat it as deleted or confirm with the user; do not default to keeping it long-term.
- When a temporary disable lacks an expiry date or owner information, mark it in the delivery and complete it; do not leave it in the diff.
