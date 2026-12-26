# Local and CI Alignment

This file defines the practice of local and CI sharing one command, pinned versions, and synthetic data, and unifies the pipeline security boundary, avoiding two configurations drifting, floating versions causing unreproducible results, or runs triggered by untrusted branches exceeding permissions. After completion, confirm local and CI read the same version declaration, and consistency defects are fixed before adding checks.

## One command and pinned versions

- The one-command principle: the bootstrap or build script (`<setup-script>`; when unconfigured, use the project's existing build script; when still unconfirmable, record the gap) must be shared by local and CI.
- The local and CI paths must read the same tool versions, environment variables, and service-image declarations.
- Toolchain, service-image, and fixture versions must be pinned and included in the repository.
- Dependency versions must be pinned by the locking mechanism of the ecosystem used.
- Pipeline references must be pinned to immutable versions; **floating tags such as `latest` are forbidden**.

| Approach | Example | Reason |
|---|---|---|
| Good | `<setup-script>` is invoked by both local and CI, and tool versions are read from the repository lockfile | A single entry; versions do not drift |
| Bad | Local installs global tools with `npm i -g` while CI uses the image's built-in version | Two configurations inevitably drift; local is green while CI is red |

## Data and actions

- Test data must use synthetic values, such as `example@test.invalid` emails and `.invalid` domain addresses; **real email and credential forms are forbidden**.
- Every run must be isolated with a unique namespace, and what that run created must be cleaned up afterward.
- Third-party CI extensions must be pinned to immutable versions, not tags.
- The pipeline must declare only minimum permissions and isolate runs from untrusted branches.

## Boundary cases

- When it cannot be confirmed whether local and CI read the same version declaration, check the entry scripts first and mark the unverified item; do not assume the two agree.
- When pipeline permissions or branch isolation cannot be confirmed from configuration, treat it as not isolated and prompt the user to check; do not default to safe.
