# Dependency Version Management

The manifest is a design document, not a convenience list, and the lock-file diff is evidence of the actual released content, avoiding uncontrolled dependency versions, forked lock files, transitive dependencies passing as direct ones, or supply-chain risk entering the release. After completion, confirm that every added and removed dependency has manifest, lock-file, and admission evidence.

## Declaration and locking

- The manifest is the project manifest file declaring dependencies and scripts; only direct dependencies may be written into the manifest, and a package may be imported only because the manifest declares it, not because another dependency installed it; dependencies imported only by tests or scripts must likewise be declared.
- Ecosystems or package managers with a lock file must commit exactly one lock file and use it as a build input, e.g., `package-lock.json`, `uv.lock`, `Cargo.lock`.
- Go pins versions in `go.mod` and stores checksums in `go.sum`; it is not handled as a generic lock file.
- When the project has CI, install in the frozen mode the ecosystem supports; when unsupported, execute an equivalent verification; **do not resolve conflicts by deleting the lock file**.
- Lock by role: applications must pin exact versions and image digests; libraries must declare supported ranges per the ecosystem's version specification (ecosystems adopting SemVer follow SemVer 2.0.0; other ecosystems follow their own specifications such as PEP 440) and verify boundaries; versions without declared support are not guaranteed usable.
- CI tooling and base images must likewise be locked and upgraded consciously.
- When the ecosystem provides a centralized version declaration mechanism, multi-package repositories must declare the same dependency's version in one place, e.g., `libs.versions.toml`, `<dependencyManagement>`, `[workspace.dependencies]`; sub-packages reference only that key.

## Updating and removal

- Updates must follow a plan, not opportunism: when an automated update tool exists, let patch versions land as changes on a fixed cadence, review release notes and breaking changes for major versions, and set a minimum release age for automated updates; when no automated update tool exists, update manually on a fixed cadence.
- Removal must be thorough: delete usage points and imports, remove the manifest entry, regenerate the lock file, then clean up related configuration, environment variables, and credentials; license declarations and the SBOM must be updated in the same change.
- Pre-release versions or commit hashes are used only when no released version is available, and it must be recorded why the pin cannot move to a version.
- When code no longer references a dependency but the manifest still declares it, the dependency is still published and scanned; removing a dependency shrinks the attack surface.

## Admission

- Reuse order: standard library and existing dependencies first, then well-maintained third-party libraries; when an existing implementation can do the job, **do not hand-write**.
- Admission must check that the maintenance record is verifiable (releases, issue responses, vulnerability fixes), that there are no known unpatched vulnerabilities, and that the license is compatible; when an owner mechanism exists, record the owner who can remove the dependency.
- Cost, install footprint, and transitive dependency count must be recorded truthfully; they constitute a rejection reason only when quantitative comparison shows a significant impact.
- Admission evidence must be submitted with the pull request.
- Private package repositories must be connected through repository configuration, with credentials injected from the CI secret store; when the package repository is unreachable, fail closed; **do not fall back to a public mirror**.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | A new dependency comes with maintenance record, vulnerability status, license, and cost notes in the PR | Admission evidence is reviewable |
| Bad | Import directly because some dependency installed it transitively, without writing the manifest | Lock-file changes no longer reflect that import |
| Boundary | A library declares `>=1.4,<2` and tests boundary versions | The supported range is explicit; no promise of old-version compatibility |

## Boundary cases

- When a dependency's maintenance record, vulnerability status, or license cannot be confirmed, mark it as unverified and treat it as not admitted.
- When it cannot be confirmed whether a pre-release version or commit hash should be used, record the blocking reason for the candidate release version; **do not default to a pre-release version**.
