# Quality Thresholds and Coverage Records

This file defines each check's command, trigger, threshold, and failure handling, the coverage recording method, and vulnerability and scan thresholds, avoiding unowned thresholds, exemptions without expiry dates, or unreproducible coverage numbers; thresholds are an audited contract, and modifying them is an audited change. After completion, confirm every threshold has an auditable command, owner, exemption, and expiry date.

## Four check elements and coverage

- Every check must contain the four elements: command, trigger, threshold, and failure handling.
- The trigger must state the applicable combination of branch, merge, and trunk events for the platform used.
- Failure handling must state blocking, retry, and escalation paths.
- Coverage records are used only to discover gaps; no universal minimum gate is set, and they do not drive adding tests.
- Excluded directories must be written into configuration and disclosed in the delivery.
- Coverage numbers must carry the generation command and tool version; neither may be missing.
- An exemption must contain the threshold, scope, approver, reason, and expiry date.
- The approver is the user's explicit consent, or per project convention a named approval from a non-author of the change (with a single maintainer, the user approves).
- An exemption missing an expiry date must be treated as an exclusion item; a record missing an approver is treated as a defect; when the project has an owner mechanism, a missing owner is treated as a defect.

## Scan thresholds

- Fix deadlines default by severity: critical and high are fixed before merge and block merge, medium within 30 days, low within 90 days; the project may override default deadlines in `<scan-config>` and record the basis.
- Dependency vulnerabilities: critical and high findings block merge; findings with no fix or not exploitable in this product's context must record a VEX assessment, exemption, and expiry date; the rest do not block.
- Dependency vulnerability severity must be rated by exploitability, exposure, and data sensitivity; every finding must have a fix deadline, with an owner attached when the project has an owner mechanism.
- Code scanning: critical and high findings block merge; the rest do not block; every finding must have a fix deadline, with an owner attached when the project has an owner mechanism.
- When the code scanner supports it, results must be uploaded as SARIF 2.1.0.
- Secret scanning: any hit blocks push and merge.
- A secret-scan bypass must have a named approval, reason, and expiry date, recorded in the alert.
- Dependency review: PRs introducing or upgrading dependencies must be checked against the vulnerability and license policy.
- Scan commands, locations, and ecosystem differences for Go, Rust, Java, C#, and others are pinned by the project's CI or local verification configuration `<scan-config>` (when unconfigured, record the gap and state the scan coverage; do not assume everything is scanned); one repository keeps only one definition.

| Approach | Example | Reason |
|---|---|---|
| Good | Dependency `lodash@4.17.20` is high and exploitable: block merge, record the owner and fix deadline `2026-01-15` | Severity, exploitability, and deadline are auditable |
| Bad | Threshold written as "code coverage as high as possible", with no command, trigger, or failure handling | It can be neither executed nor judged for compliance |
| Boundary | The vulnerability is not exploitable in the service but cannot be upgraded: record the VEX assessment, exemption reason, and expiry date `2026-02-28` | There is a checkable exception with a deadline |

## Boundary cases

- When a vulnerability's exploitability or fix deadline cannot be confirmed, treat it as blocking merge first and mark the unverified item; do not downgrade the severity on your own.
- When the project owner or approver cannot be confirmed, mark the gap and require it to be filled; **do not substitute a team default for a named approval**.
