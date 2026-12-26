# Generated Code and Vendored Third-Party Code

This file defines exclusion markers, modification method, and drift verification; generated code and vendored third-party code belong to the generator or the upstream project, avoiding manual edits being overwritten by the next generation, generated diffs mixing in manual changes, or third-party code being reshaped by local rules. After completion, confirm that generated directories have reviewable exclusions and that changes attach regeneration and drift-check results.

## Exclusion and header markers

- Generated directories and vendored third-party code must be excluded from formatting and style rules; exclusions must be written into reviewable tool configuration, noting the generator or upstream project.
- Generated output must carry a machine-detectable header stating the generator, version, and command; exclusion must be implemented by that marker and directory declaration, not by a manual list of individual files.

## Modification method

- **Do not hand-edit generated code**; generated diffs must not mix in manual edits; on drift, go back to the generator to fix.
- Local patches must live outside the generated tree, with an upstream reference; when an owner mechanism exists, attach an owner; remove them after the upstream fix.
- The repository must regenerate in automated verification and fail on drift; when the generator has its own verification mode, use it, otherwise compare the working tree against committed output.
- Vendored third-party code must be imported through one boundary; upgrading or replacing touches only one file; keep the original style and comments inside that boundary, not reshaped by this skill's rules; **do not modify vendored files directly** — deliver fixes as standalone patch files or a maintained fork, remove them after the upstream fix, and report the issue upstream.
- Distinguish generated source from build output: generated clients and lock files are committed; `dist/`, caches, and compiled artifacts are ignored.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | Rerun `openapi-generator` to produce the client; CI compares working-tree drift | Generated code is reproducible; drift is exposed before merging |
| Bad | Add a field manually inside the generated client | The next generation overwrites the change, and drift check fails |
| Boundary | The local patch lives outside the generated tree and connects through a single import boundary | Third-party code is not modified; easy to remove after the upstream fix |

## Boundary cases

- When it cannot be confirmed whether a directory is generated output or hand-written code, check header markers and generation configuration; when still unconfirmable, treat it as hand-written code and record the basis for the judgment.
- When regeneration or drift check cannot be executed, mark the generated-code change as unverified; **do not merge hand-edited generated code**.
