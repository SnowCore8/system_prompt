# Requirements and Acceptance Criteria

## Requirement record

| Field | Purpose |
|---|---|
| ID and version | Stable reference across design, build, test, and change records |
| Statement | One testable requirement using "shall" or an equivalent clear obligation |
| Type | Business, functional, non-functional, interface, data, transition, compliance, or quality |
| Source and rationale | Stakeholder, document, date, and why the requirement exists |
| Priority | Agreed classification such as MoSCoW; record who set it and when |
| Acceptance criteria | Observable conditions and tolerance that determine acceptance |
| Verification | Inspection, demonstration, test, analysis, or document review, with responsible role |
| Links | Objective, WBS element, deliverable, risk, and change record |
| Status | Proposed, agreed, baselined, changed, deferred, rejected, or verified |

## Quality checks

- Ambiguous words such as fast, user-friendly, secure, or reasonable need a measurable threshold or a referenced standard.
- Split compound requirements that combine different actors, behaviors, or acceptance conditions.
- State constraints and assumptions separately; do not hide a design preference inside a requirement.
- Include non-functional thresholds for performance, availability, security, accessibility, capacity, recovery, and supportability where relevant.
- Check negative paths, boundary values, permissions, data retention, audit, migration, and operational handover requirements.
- Prefer verifiable acceptance criteria in Given/When/Then or equivalent condition-action-result form when behavior is complex.

## Prioritization and conflict handling

- Use MoSCoW, WSJF, or another agreed method consistently; record the objective basis rather than a stakeholder's volume.
- Distinguish mandatory compliance or safety requirements from desirable scope; do not let a mandatory item be deprioritized without an authorized risk acceptance.
- When two requirements conflict, record both IDs, the conflict, affected stakeholders, options, and the decision owner; update the register only after a recorded decision.
- If a requirement arrives after baseline, treat it as a change request; do not overwrite the baseline text.

## Example (illustrative)

`REQ-014`: The monthly report shall be generated within 15 minutes of data-cutoff for a dataset of up to 200,000 records. Acceptance is verified by a timed test on the agreed test environment using dataset `DS-2026-03`; the owner is the reporting lead. The priority is `Must`; status is `proposed` until the performance baseline is confirmed.
