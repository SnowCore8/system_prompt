# In-Module File and Resource Layout

Project-level directory, package, and workspace boundaries are adjudicated by `user-project-structure`; this file defines only placement inside a module, avoiding file-responsibility inflation, global junk piles, or file moves mixed with logic edits. After completion, confirm that every file has a single responsibility and that moves and edits are committed separately.

## Files

- Every file must have only one cohesive reason to change; application code triggers a warning at `<warn-lines>` lines and must be split at `<split-lines>` lines (defaults 300 and 500); when a file gains a second responsibility, split it even below the line threshold.
- Files and resources must be placed by responsibility, not by layer; directory and file naming forms (collection plural, single feature singular, avoiding ownerless directories such as `utils/`) are adjudicated by `user-naming`.
- Constants, types, and helper functions in a single file must be placed near their use; when shared by multiple files, promote them to a common file inside the module; do not add a global junk pile.
- A file move is a structural change and must be implemented separately from logic edits; move targets and reference updates follow the safe techniques of `user-implementation`.

## Resources and test data

- Static resources must be placed in directories by type; resource names, scales, and forbidden content are adjudicated by `user-naming`.
- Test fixtures, snapshots, and benchmark files must live in the module's test-data directory; the directory name is adjudicated by `user-naming`.
- Migration file naming and ordering rules are adjudicated by `user-naming`; generated data and compressed resources are build inputs and do not participate in manual layout.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | One file handles only order parsing, helpers placed nearby | Single reason to change; the reader need not search across directories |
| Bad | Add a `utils/` directory piling functions shared by modules | An ownerless directory becomes a junk pile; responsibility boundaries disappear |
| Boundary | Split a file of only 200 lines when it carries pricing and notification | Below the line threshold, but split by responsibility |

## Boundary cases

- When it cannot be confirmed whether two functions change for the same reason, treat them as two responsibilities and record the basis for the judgment.
- When a resource directory's naming convention cannot be confirmed, check `user-naming`; when still unconfirmable, follow the adjacent module's convention and mark the assumption.
