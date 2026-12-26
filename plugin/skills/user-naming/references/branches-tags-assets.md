# Branch, Tag, and Asset Naming

This file defines the forms and sources of branches, tags, assets, and GitHub naming artifacts, avoiding branch names not filterable by type, release tags not matching SemVer, and asset names drifting with campaigns or people causing broken links. After completion, confirm branches are filterable by type, release tags are parseable as SemVer 2.0.0 by tooling, asset and resource names are stable and reusable, and GitHub naming follows the controlled vocabulary and stable identifiers.

## Branches and tags

- Branch names must use the `type/short-description` form, e.g. `feat/order-export`.
- Branch descriptions must use short hyphen-separated kebab-case; **do not include numbers or people's names**.
- Release tags must follow SemVer 2.0.0 with a `v` prefix, e.g. `v1.4.0`; pre-releases must carry a suffix, e.g. `v1.4.0-rc.1`.

## GitHub naming

- When using GitHub issues, new labels must come from the controlled vocabulary's lowercase values, and multi-word labels uniformly use one of hyphen or space; GitHub default labels such as `good first issue` keep their original wording; the label vocabulary must live in the repository, and new entries must first be checked for synonyms.
- Repository names must use lowercase kebab-case.
- Workflows, jobs, and reusable actions must use stable identifiers.
- The release title must equal the release tag name.

## Asset and infrastructure names

- Static asset file names must use kebab-case, carrying a multiplier or size when relevant, e.g. `logo-dark.svg`, `hero-image@2x.png`.
- Static asset file names **must not encode marketing campaigns or people's names**.
- Documentation files must use kebab-case; when the project adopts ADRs, the number must be four digits.
- Documentation anchors must stay stable and not change with heading wording.
- Domains, container names, and resource names must use lowercase DNS-compatible names; environment and owner go into resource tags.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | `feat/order-export`, `v1.4.0-rc.1`, `logo-dark.svg` | Matches branch, release tag, and asset forms |
| Bad | `feature/fix-123`, `v1.4`, `summer-sale-banner@2x.png` | Branch contains a number, version not SemVer, asset name encodes a campaign |
| Boundary | `docs/order-state` | Documentation branches also use short kebab-case, without borrowing the ADR four-digit number |

## Boundary cases

- When the project's controlled label vocabulary or SemVer exceptions are not declared in the repository, check existing tags and release conventions first; when still unconfirmable, mark the assumption in the delivery and ask the user to confirm; **do not extend the vocabulary on your own**.
