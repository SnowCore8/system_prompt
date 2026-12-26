# Directory and Package Boundaries

This file defines the physical boundaries of top-level directories, packages, and workspaces, avoiding directories mixed along two axes, unowned directories piling up, and packages importing each other while bypassing public entries. After completion, confirm every top-level code directory has a single responsibility and an owner, and package boundaries and projection lists are synchronously checkable.

## Top-level directory organization

- Every top-level code directory must correspond to one module or package, with a single responsibility and a clear owner.
- At the same layer, organize along one axis only; **feature and layer must not be mixed**.
- `utils`, `common`, and `misc` directories with no owner, no boundary, and no tests must not be kept: split them by domain into the matching modules, and put truly generic ones into an owned shared package; a shared directory with ownership and a contract may exist.
- The project must pick one form by package boundary: a single-package application, a single-package reusable library, or a multi-package project; a multi-package project may live in a monorepo or span multiple repositories; **do not mix directory conventions of different forms**.

## Packages and workspaces

- Every package must have a manifest, public entry, tests, and a version policy or a private marker.
- The workspace root only orchestrates and holds shared configuration; **it must not carry business implementation**.
- Applications must depend only on packages' public entries; **applications must not import each other**; packages depend on more stable packages.
- When adding or moving a package, update the project's adopted owner mapping and the pipelines depending on it in the same change.

## Non-code directories

- `docs`, `tools`, `generated`, `vendor`, and platform directories must be listed separately by purpose, stating the owner and read-only or generated rules.
- Hosting platform configuration directories must carry pipelines, actions, and templates per platform convention; **do not store business code there**.
- Build artifacts and caches **must not enter the source tree**; tests must live near modules or in module-mirroring directories, and cross-module tests go only through the public surface.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | `billing/`, `orders/` as domain top-levels, `shared/` with an owner and contract | Single responsibility and clear ownership |
| Bad | Top level has both `controllers/`, `services/` and `billing/`, `orders/` | One layer mixes the technical and feature axes |
| Boundary | `generated/` listed separately with owner and read-only rules stated | Non-code directories listed separately by purpose |

## Boundary cases

- When the directory tree, manifests, or owner mapping is incomplete, read the existing configuration first and mark the missing items; when ownership cannot be confirmed, list the candidate ownerships and impact scope and request user confirmation; **do not create an unowned directory**.
