# Quality Plan and Acceptance Design

## Quality plan contents

| Component | What to define |
|---|---|
| Quality objectives | Measurable alignment with requirements, customer expectations, and compliance obligations |
| Standards | Named internal or external standards, contractual criteria, regulatory thresholds, and applicability |
| Roles and authority | Quality owner, reviewers, acceptance authority, escalation route, and independence requirements |
| Assurance activities | Process reviews, audits, peer reviews, supplier assessments, and readiness checks with timing |
| Control activities | Inspections, tests, demonstrations, measurements, document reviews, and acceptance events |
| Acceptance workflow | Entry criteria, required evidence, decision options, sign-off record, conditional acceptance, and handover |
| Metrics and reporting | Defect density, escaped defects, first-pass acceptance, rework, audit closure, and trend cadence |
| Tailoring | Which activities are mandatory, scaled, or waived with authority and rationale |

## Assurance versus control

- Quality assurance asks whether the process and system are capable of producing quality; examples include process audits, checklist adoption checks, and supplier capability reviews.
- Quality control asks whether a deliverable meets its criteria; examples include test execution, inspection, demonstration, and acceptance review.
- Use both: control catches defects in deliverables, while assurance reduces recurrence and systemic failure.
- Define independence where required: a reviewer or acceptance authority should not approve their own sole work when policy or risk demands separation of duties.

## Acceptance record fields

- Deliverable ID and version, acceptance criteria and verification evidence, reviewer or acceptance authority, date, decision (accepted, conditionally accepted, rejected), conditions or defects, and follow-up action.
- Conditionally accepted items require a closure date, owner, and risk acknowledgment; do not treat conditional acceptance as full acceptance in status reporting.
- Store evidence references and version identifiers so the decision can be audited later.
