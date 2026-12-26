# Threat model

This file describes the assets, trust boundaries, threats, and controls of this repository and its release artifacts, as the security basis for coding changes and releases.

This file applies to security review of coding changes and releases; the maintainer is SnowCore8. The handling process and reporting channel are in [SECURITY.md](../SECURITY.md); this file does not replace item-by-item threat modeling, professional security review, or scan evidence.

## Position in coding changes

| Stage | Role of this file | Boundary |
|---|---|---|
| Design | Confirm assets, boundaries, and affected controls before a change | Does not replace item-by-item threat modeling and professional security review |
| Verification | Check that controls still hold and residual risks are recorded | Does not replace scan output and test evidence |
| Release | Review artifacts, credentials, and download paths before release | Does not replace the release checklist and checksum verification |

## Assets

| Asset | Location | Why it matters |
|---|---|---|
| Global agent behavior constraints and the 17 skills | Rules and skills in `plugin/` | They enter the model context and directly determine agent behavior |
| Hook and DSH provider code | Hooks and providers in `plugin/` | They run on the user's machine with user privileges |
| Release artifacts | Two zips, two npm packages, the SBOM, and SHA256 | The object users install; replacing them equals replacing the code |
| Release credentials | GitHub Actions secrets, npm token | Can publish or overwrite artifacts |
| User local state | Clock state file under the plugin data directory | Contains a session identifier hash, turn, step, and two reading times; no conversation content |

## Trust boundaries

1. Contributor and maintainer → repository: write and review the global agent behavior constraints, skills, hooks, and scripts.
2. Repository → CI: GitHub Actions validation, assembly, and release.
3. CI → artifacts: `scripts/dist.sh` generates the zips and checksums; the `release` workflow publishes the npm packages and Release attachments.
4. Artifacts → user machine: enter the user environment through npm, GitHub Release, and plugin installation.
5. Host → hook: the hook receives the JSON payload through stdin.
6. Hook → model context: inject text at session start, prompt submission, before tool calls, subagent start, and post-compaction restore.

## Threats and controls

| ID | Threat | Path | Control | Residual risk |
|---|---|---|---|---|
| T1 | Global agent behavior constraints or a skill is tampered with and model behavior is hijacked | Commit, PR, installation package | `CODEOWNERS` full-path assignment and review convention; single source of truth and script assembly; `scripts/check.sh` before release; zip structure validation; npm provenance and build provenance | Single maintainer; artifact signing is not yet enabled |
| T2 | Artifact is replaced or downgraded | npm, Release, download chain | HTTPS; published SHA256; SBOM; in-package manifest version check; reproducible builds; npm provenance and build provenance | Users must verify checksums themselves; the registry and CDN are not controlled by this repository |
| T3 | Hook receives malicious or malformed input | stdin payload | Only `JSON.parse`, no `eval`, no subprocess, no network; non-object payloads return directly; exceptions are silent with exit code 0; 10-second timeout | Host vulnerabilities are out of scope |
| T4 | Path traversal or symlink | Assembly, zip, hook reading | Zero symlinks in assembly and in-package; zip validation rejects symlinks and caches; reading is limited to fixed file names; state writing is limited to the plugin data directory | Environment variables can point to arbitrary directories and are treated as user input |
| T5 | Credential leak | Commit, log, CI | gitleaks full-history scan (downloaded binary checked against a fixed SHA256); sensitive file ignore and check; the repository stores no keys | Token permissions and rotation depend on manual operation |
| T6 | Dependency supply-chain poisoning | pip, npm, GitHub Actions | Version pinning and hash locking; `pip-audit`; Dependabot; actions pinned by SHA; npm lockfile | Upstream 0day and poisoning can still happen |
| T7 | Injected content bloats or degrades | Session start and post-compaction injection | Post-compaction restore triggers re-injection of the full constraints; Qoder CLI reads the in-package rules at SessionStart, removes the header, then injects; the reminder is injected at user submission, before tool calls, and at subagent start; the time reading is injected at user submission and before tool calls | Users must read the global agent behavior constraints manually |
| T8 | Local state leak | Plugin data directory | The state file only contains the session hash, turn, step, and two reading times, stored per session in separate files; no network calls | Directory permissions are managed by the host |
| T9 | Release pipeline abuse | tag, workflow, secrets | Tag and version manifest consistency check; the release workflow is granted only contents, id-token, and attestations; npm publish with provenance; full validation re-run before release | When the maintainer account is compromised there is no trusted third-party blocking |

## Trust assumptions

- The host CLI and Node runtime are trusted; this repository does not defend against host vulnerabilities or already-compromised user environments.
- Users install the packages published by this repository and verify SHA256 themselves; the npm and GitHub transport layers are trusted.
- `QODER_PLUGIN_ROOT`, `QODER_PLUGIN_DATA`, `DSH_HOME`, and `DSH_AGENTS_HOME` are treated as user-controllable path inputs; `QODER_CLI`/`QODERCN_CLI` control whether the Qoder CLI injects the full text, and `SE_TIME_REFRESH_MS` controls time reading throttling.
- Injected content comes only from in-package files and the user's own rules files.

## Review and updates

- Update this file for every security-related change, new hook, changed injection path, new dependency, or new environment variable.
- Before each release, review whether the controls for T1, T2, T5, and T9 still hold.
- Owner: the maintainer; record location: this file and [SECURITY.md](../SECURITY.md).
- Before delivering a security-related change, check that the affected assets, trust boundaries, controls, and residual risks are updated, and keep the review conclusion; before each release, confirm the T1, T2, T5, and T9 controls hold and that this file is consistent with `SECURITY.md` and the release checklist.
- When adding a hook, environment variable, or dependency, confirm the corresponding threat path and control are written into this file, and tests cover the relevant control.
