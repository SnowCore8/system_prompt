# Security Policy

This file specifies this repository's security responsibilities, supported versions, vulnerability reporting, and handling process.

This repository is a coding constraints suite for coding agents: one global agent behavior constraints file, 17 skills, and two plugin packages for Qoder and DeepSeek Harness. The executable parts are the plugin hooks, the scripts inside skills, the DSH provider code, the Markdown validator, and the release and validation scripts under `scripts/`. This file applies to this repository's security responsibilities, supported versions, vulnerability reporting, and handling process; it does not replace the global agent behavior constraints, the coding skills, or the release manual; authorization and loss-stop rules during handling are adjudicated by the rules inside `plugin/`, and this file does not copy their clauses. Maintainer: SnowCore8.

## Security responsibilities

| Activity | Security responsibility | Evidence |
|---|---|---|
| Design | Complete the threat model, dependency admission, license and privacy impact assessment, and fix the key and permission policies | Threat model, dependency conclusions, license details |
| Build | Secrets do not enter the repository or logs; errors and logs do not leak internal addresses or personal information | Diffs, secret scan results, dependency review |
| Verification | Dependency vulnerabilities, secret scanning, licenses, SBOM, and privacy checks; merge only when the security conclusion is independent | Scan output, SBOM, security conclusion |
| Release | Verify artifact provenance, checksums, and package contents; the release process introduces no new credentials | Release records, checksums, provenance, Release attachments |
| Operations | Vulnerability monitoring, patch releases, incident response, and rotation | Patch records, incident reviews, rotation confirmation |
| Retirement | Leak retrospective, updating the threat model, runbooks, and tests | Retrospective records, action items, rotation confirmation |

When a confirmed leak or actively exploited vulnerability is found, first implement loss-stop per the emergency exception, then preserve evidence and report; do not continue operations or clean up traces before the investigation ends.

## Supported versions

Security fixes land on the latest commit of `master`, and a new patch version is released per SemVer (see [docs/release.md](docs/release.md) for version rules and the release process). The repository does not maintain other version branches; issues in released versions are fixed by new versions, without reusing released version numbers or re-tagging the same tag.

## Reporting vulnerabilities

Preferred: GitHub's private vulnerability reporting: the repository page Security → Report a vulnerability (the repository has this entry enabled). When the entry is unavailable, contact the maintainer directly by email at snowcore8@gmail.com; do not open a public issue, and do not disclose details on other public channels. Please include in the report: the affected files or paths, reproduction steps and the required environment, the impact scope (e.g. arbitrary command execution, path traversal, information disclosure), and a suggested fix (if any).

Personal information and internal addresses in the report are handled per the minimum necessary principle and are not restated in fix records.

## Handling process

- Target deadlines: acknowledge receipt within 2 working days, give a preliminary assessment within 5 working days, and fix critical issues within 7 calendar days. Under single-maintainer conditions these are best-effort targets and do not constitute an SLA; when it is confirmed that a target cannot be met, state the progress and the estimated time.
- Fixes and verification do not disclose details before release, and disclose details after release; the default coordinated disclosure period is 90 days.
- The fix itself follows the coding constraints: record the impact and stop conditions, keep verification evidence, release a fix version, and complete the retrospective and action items.
- Do not delete logs or evidence during handling; when cleanup is needed, first complete the impact scope confirmation.
- Factual errors and wording disputes in documentation content are not security vulnerabilities and are handled as ordinary change requests.
- Handling must meet the deadline targets, non-disclosure of details before release, and coordinated disclosure requirements; after handling, complete the retrospective and register action items.

## Scope

- In scope: the hook scripts inside `plugin/` (copied into the Qoder package's `scripts/` by `scripts/materialize.sh`), the scripts inside `plugin/skills/` (e.g. `plugin/skills/user-skill-review/scripts/audit-skill.mjs`), the scripts under `scripts/` and `scripts/mdcheck/`, the DSH provider code and Qoder hook manifests inside `plugin/`, the release and validation pipelines in `.github/workflows/`, and the release artifacts.
- Out of scope: compliance judgments of specification text, and vulnerabilities of the third-party tools (Qoder, DeepSeek Harness) themselves.

## The repository's own security constraints

- Do not store passwords, private keys, secret API keys, session tokens, or connection strings containing credentials; examples and tests use fake values.
- Protected files (`*.pem`, `*.key`, `.env`, `*.secret`, `credentials.*`) do not enter the repository; `.gitignore` covers local configuration, database dumps, and host local settings.
- Injected content enters the model context, so sensitive content is not written into the global agent behavior constraints or the skills; install only packages from trusted sources and verify SHA256.
- Adding a dependency requires verifying its maintenance status, known vulnerabilities, license compatibility, and removal path; a dependency without a conclusion does not enter the release.

## Threat model

See [docs/threat-model.md](docs/threat-model.md) for assets, trust boundaries, threats, controls, and residual risk; review it before every security-related change and every release, and keep the review conclusion with the verification evidence.

- Before delivery, confirm that security-related changes have updated the threat model and recorded evidence, and have not introduced secrets, internal addresses, or protected files; before release, confirm that artifact provenance, checksums, provenance, and the security reporting channel are reachable.
