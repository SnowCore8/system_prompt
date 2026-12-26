# File Headers and Package Comments

This file defines the content and placement of file headers and package or module responsibility comments, avoiding file headers rotting by repeating commit metadata, or author banners obscuring the file's real purpose and invariants. After completion, confirm that file headers only state purpose, scope, and invariants and sit in the first comment position.

A file header states a file's purpose, scope, and invariants, helping the reader judge on the first screen whether this is the right place; a package comment states the overall responsibility of a package or module.

## Rules

- A file header must state the file's purpose, scope, and invariants.
- The file header must occupy the first comment position, immediately after the legal header.
- **Do not write author banners, dates, or change records in the file header**; commit metadata carries that information, and repeating it in the file header is rot.
- A package comment must state the package or module's overall responsibility: `// Package billing reconciles invoices.`
- The meaning or invariant of a type, field, or enum member must be commented when it cannot be learned directly from the name and type, and the comment must not repeat the field name.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | `// Reconciles invoice batches; retries stay idempotent across restarts.` | File header states purpose, scope, and invariants |
| Good | `// Package billing reconciles invoices.` | Package comment states the overall responsibility |
| Bad | Per-file author banner and date | Authors and dates belong to the commit record |
| Good | Commenting the field invariant "non-null and ordered" | Adds information the type cannot express |
| Bad | A comment repeating the field name | Provides no information beyond the field name |

## Boundary cases

- When the project's license header is missing or its placement is unclear, first confirm the placement per project policy; do not put the file header before the legal header.
- When unable to judge whether a note belongs to the file header or the design documentation, content beyond purpose, scope, and invariants must move into documentation and be linked.
