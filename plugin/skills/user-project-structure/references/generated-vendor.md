# Generated and Vendor Directories

This file defines the ownership, source, and boundaries of these directories, avoiding hand-edited artifacts being lost at the next generation or upgrade, and vendored code losing its source and ownership after mixing into business boundaries. The editing discipline, formatting, and lint exclusion of generated and third-party code follow `user-code-style`. After completion, confirm generated and vendor directories all have a source, owner, and directory boundary.

## Generated directories

- Every generated directory must state its generation command, source, and owner; artifacts are read-only, and are regenerated after the generator or source comments change.
- The editing discipline, formatting, and lint exclusion of generated directories follow `user-code-style`; generated directories must be included in the build and checks; **generated artifacts must not be committed into the repository's editable area**.
- The generation command must be included in the build or scripts, ensuring anyone can reproduce the same artifact.

## Third-party vendor code

- Vendor or equivalent directories must keep the upstream source, version, and patch record; **do not rewrite them as own code**.
- Fixes and patch delivery for third-party code, and the discipline of not modifying them directly, follow `user-code-style`; this skill requires keeping the original comments and license headers, and cleaning up the patch record after an upstream fix.

## Platform and tool directories

- Local actions or equivalent extensions at platform-conventional paths, and helper scripts under `tools`, must be placed as reusable units with owners stated.
- Platform-generated and downloaded cache directories must be added to ignore rules; **do not let them enter the source tree or release artifacts**.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | `generated/api/` carries the generation command, source, and owner; generated artifacts are committed or ignored per project convention, always reproducible and participating in build checks | Reproducible and not hand-edited |
| Bad | Modifying `vendor/lib/formatter.py` directly without recording the upstream and patch | An upgrade overwrites the modification and loses the source |
| Boundary | A third-party defect is delivered as `patches/formatter.patch` with the upstream version recorded | The patch is stored separately and the upstream version is traceable |

## Boundary cases

- When it cannot be confirmed whether a directory is a generated artifact or hand-maintained, or the upstream version is unqueryable, mark the source as pending confirmation and keep it read-only; **do not delete or rewrite on a guess**.
