# Documentation: README and Project Entry

This file defines the section order of the entry page, entry links, and quick-start verification, avoiding readers not finding installation steps in the feature list, entry pages duplicating details into multiple authoritative copies, or an unverified quick start shipping with a release. After completion, confirm the quick start passes in a clean environment and details appear only as links.

## Page structure

- The README must state in one sentence what the project is and who it is for, followed in order by installation, a quick start producing a visible result, configuration, documentation links, and the license.
- Scope and "what it does not do" must be at the top.
- No feature tour may be placed before the first runnable command.
- Every example must give a copyable command and working directory.
- Example output must be copied from a real run and state the version.

## Entry and links

- Contribution details belong to CONTRIBUTING, vulnerability report details to SECURITY, and support scope details to SUPPORT.
- The README keeps only entry links for these topics; **do not copy details**.
- The quick start must be verified in a clean environment before every release.
- **A broken quick start is worse than none; do not release when verification fails.**

## Anti-patterns

| Approach | Example | Reason |
|---|---|---|
| Good | The top states "a task queue for Node.js backend teams; does not handle scheduled jobs", followed by installation and quick start | Readers can first judge applicability, then start operating |
| Bad | The first half of the README lists 20 features and the install command hides at the end | Readers cannot judge what to install first, nor find the entry |
| Bad | The README says "multi-tenant isolation will be supported" while the repository has no such implementation | Writing a plan as released behavior; readers develop against behavior that does not exist |
| Bad | The README and the doc site each maintain a copy of the configuration field documentation | Two copies inevitably diverge; only one authoritative page should remain |
| Boundary | The README says "see the doc site for configuration" and gives the link | Details are not copied into the README and the entry still points to the authoritative page |

## Boundary cases

- When the project audience, first runnable result, or applicable version is unclear, confirm with the user or mark the assumption first; do not fill with vague wording like "for all developers".
- When the quick start cannot be executed in a clean environment, mark "unverified" and the blocking reason; do not claim it passes by past experience.
