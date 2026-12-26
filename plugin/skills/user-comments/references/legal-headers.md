# Legal Headers

This file defines the content, placement, and byte-level form of license headers and copyright notices, avoiding legal and build-compliance risk from hand-rewriting license text, inventing SPDX identifiers, or deleting third-party notices. After completion, confirm that license headers are written by the tool and consistent with the SPDX License List.

Legal headers carry license and copyright facts; they are legal and build-level factual records; their content, placement, and byte-level form are decided by the license tool and project policy.

## Rules

- The placement of a license header is specified by the license tool or project policy, usually in the first few lines of the file, before imports and doc comments.
- License identifiers must be taken from the SPDX License List and written as `SPDX-License-Identifier: <ID>`, for example `SPDX-License-Identifier: Apache-2.0`.
- **Do not invent SPDX identifiers or rewrite license text.**
- The original rightsholder's copyright line must be kept; adding contributor lines follows project policy, not personal preference.
- **Do not delete or reorder headers in vendored third-party code**; keep the original notice, and add the project's NOTICE entry only when the license or project policy requires it.
- License headers must use the standard SPDX form; when the project has a license tool the tool (such as `reuse annotate` or `addlicense`) must write and update them; **do not hand-assemble variants**.
- A legal header does not replace the license file; the full text must be linked, not pasted into every file.
- Removing a header is a legal and build-level change and must be decided by the project owner; it must not be implemented as one cleanup pass.
- Generated files must get their header from the generator template; **fix the template, not the output files one by one**.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | A standard header written by `addlicense` | The tool can verify byte-level consistency |
| Bad | A hand-assembled header variant | Inconsistent with the license text and not machine-verifiable |
| Good | Generated file headers produced uniformly by the template | Stays consistent after regeneration |
| Bad | Hand-fixing generated files one by one | Regeneration overwrites the hand fixes |

## Boundary cases

- When it is unclear whether the project configures a license tool or policy, first query the project configuration and maintainers; do not choose the identifier or placement by preference.
- When the SPDX identifier disagrees with the project license, mark the conflict and let the project owner adjudicate; do not replace it on your own.
