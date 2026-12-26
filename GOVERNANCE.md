# Maintenance and Decisions

This file specifies this repository's decision, review, and release rules, and applies to the maintainer's handling of scope, coding review, security, and release matters. For the day-to-day process and validation requirements, see [CONTRIBUTING.md](CONTRIBUTING.md); the rules of the global agent behavior constraints and the coding skills are adjudicated by the rules and skills inside `plugin/`. Maintainer: SnowCore8 (repository owner).

## Scope of application

This file applies to this repository's scope decisions, coding review, security, and release matters; it does not replace the global agent behavior constraints or the coding skill rules. Decision, review, and release conclusions are written into commit messages, PRs, the changelog, or exception records; conclusions without a record do not take effect.

## Roles and decision authority

This repository is maintained by a single person; roles may be held concurrently; the independent review and self-approval restrictions are not lifted by holding multiple roles, and release changes are handled per the Release section.

| Role | Held by in this repository | Main decisions | Record location |
|---|---|---|---|
| Maintainer | SnowCore8 | Scope, priorities, release and retirement | Commit messages, PRs, changelog |
| Coding review | Maintainer; external reviewers may be invited | Coding rule semantics, boundaries, and regression conclusions | PR records, validation output |
| Security / compliance | Maintainer | Vulnerability handling, dependency and license conclusions | [SECURITY.md](SECURITY.md), exception records |
| Independent reviewer | External contributors, users, or other maintainers | Independent conclusions on security, credentials, and irreversible operations; release changes reviewed when available | PR or commit records |
| Human approver | Maintainer or user | Per-instance consent for production releases, irreversible operations, and security exceptions | Explicit approval in a commit or PR |

Agents may collect evidence and draft checklists, but must not approve production releases, irreversible operations, or security exceptions on behalf of humans, and must not interpret the user's silence as consent.

## Decision matters

| Matter | Decider | Minimum evidence |
|---|---|---|
| Semantic change to the global agent behavior constraints | Maintainer | Motivation, impact scope, rollback method, validation output |
| Skill content or boundary adjustment | Maintainer | List of affected skills, semantic verification conclusion, validation output |
| Assembly, packaging, and CI changes | Maintainer | Assembly result, package manifest consistency, rollbackability statement |
| Version and release | Maintainer | Release checklist, `release` workflow result |
| Vulnerability and leak handling | Per [SECURITY.md](SECURITY.md) | Report, impact scope, fix and disclosure record |

## Review

- Changes are merged after maintainer review; external contributions or changes needing independent review are reviewed through PR records. `.github/CODEOWNERS` assigns all paths to the repository owner; branch protection is currently not enabled, and review relies on conventions and PR records.
- Coding rule changes are checked at least for: rule decidability, cross-reference existence, no verbatim duplication; related tests are run per the change scope, and `scripts/check.sh` is run for cross-module, shared-configuration, dependency, or build-system changes or before delivery.
- Security, credential, and irreversible operation changes must obtain independent review; the review conclusion must not be self-approved by the executor; release change authorization and evidence follow the Release section.
- There is currently no standing second reviewer. When an independent conclusion cannot be obtained, narrow the change scope or split into batches that can be independently re-verified; if still infeasible, keep Hold; do not substitute self-check for independent review. The Hold requirement of this clause does not apply to release changes.
- The PR template requires pasting the real output and exit code of `scripts/check.sh`; verifications not run are written as "not run".
- Changes involving the global agent behavior constraints, plugin manifests, release scripts, or version numbers are checked during review for whether [CHANGELOG.md](CHANGELOG.md) is synced.
- When a reviewer finds they lack the professional capability or time, or has a conflict of interest, they should recuse themselves and not issue a formal review.

## Independent review

Security, credential, and irreversible operation changes obtain independent conclusions in the following order:

1. An external contributor, user, or other maintainer issues the review conclusion, written into the PR or commit record.
2. When an independent conclusion cannot be obtained, narrow the change scope, or split into batches that can be independently re-verified against the same evidence.
3. When the above methods are still infeasible, keep Hold; do not register an exception release.

Release changes do not follow the above Hold process: authorization is based on the maintainer explicitly tagging and pushing, and `scripts/check.sh` passing before the push; independent review is performed when available and is not a release-blocking gate.

## Release

- Releases are performed by the maintainer: version, tag, packaging, rollback, and announcements follow [docs/release.md](docs/release.md).
- Release authorization is based on the maintainer explicitly tagging and pushing; one explicit release objective consent covers that version's tag push and the subsequent npm publish and Release creation in the `release` workflow. The `release` environment currently has no protection rules, and the workflow does not declare `environment: release`; if an approval gate is needed, first configure required reviewers, then declare the environment in `release.yml`.
- Release completion is based on the `release` workflow succeeding; npm package registry index delay is not a release condition, and no manual polling confirmation is done.
- Branch protection targets requiring the `check` status to pass on `master`, forbidding force push, requiring linear history, and protecting `v*` tags; currently not enabled, constrained by the `check` workflow, CODEOWNERS, and the PR template.
- Before external distribution, complete: dual license distributed with the package, artifact checksums, build provenance (provenance and attestation), security reporting channel reachable.
- After release, verify artifacts and attachments, record deviations, and write action items into subsequent change requests.
- Before release, confirm that release authorization, `scripts/check.sh`, the tag, and the workflow results conform to this section, and truthfully record the current state of no branch protection and no second reviewer.

## Records and escalation

- Record locations: normative semantic and structural changes are written into commit messages and PRs; observable changes are written into [CHANGELOG.md](CHANGELOG.md); process and documentation write current facts, not sources, dates, or old-new comparisons; migration and rollback steps are written in the CHANGELOG and release notes.
- Escalation triggers: unconfirmed key dependencies, two consecutive rounds of rework, conflicting evidence, security or irreversible risk, role vacancy.
- The escalation record states at least: unresolved items, tried approaches, impact, available decisions, recommendation, and the latest decision time. While waiting for a decision, stop the affected work; unaffected matters may proceed in parallel.
- Before delivery, confirm that the decider, evidence, and record location are stated, and that security, credential, and irreversible operation changes have obtained independent conclusions or are kept on Hold; review records contain reviewable evidence or the source of explicit approval, and no conclusion without a record appears.

## Files not provided

- `CODE_OF_CONDUCT.md` and issue templates are not provided: the repository is maintained by a single person, external contributions are accepted per [CONTRIBUTING.md](CONTRIBUTING.md) and the PR template, and no response deadline is promised for general external contributions; target deadlines for security reports are in [SECURITY.md](SECURITY.md), best-effort and not an SLA.
- No independent security response team is provided: security response is borne by the maintainer, process in [SECURITY.md](SECURITY.md).
