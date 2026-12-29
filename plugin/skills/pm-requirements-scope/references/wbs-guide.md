# Work Breakdown Structure Guide

## Decomposition rules

- Decompose by deliverables or outcomes, not by organizational unit unless the governance model requires it.
- Apply the 100% rule: the sum of children covers all work of the parent and nothing outside the parent's scope.
- Stop decomposing when a work package can be estimated, assigned, scheduled, and accepted with clear exit criteria; typically 8 to 80 effort hours, adjusted for context.
- Keep each work package with one accountable owner and explicit dependencies, inputs, outputs, and acceptance criteria.
- Use consistent numbering so scope, schedule, cost, risk, and change records can reference the same element.
- Include enabling work such as integration, migration, testing, training, documentation, and operational handover; do not hide it as overhead.

## WBS dictionary fields

| Field | Content |
|---|---|
| WBS ID and name | Unique identifier and deliverable-oriented title |
| Parent and children | Hierarchy and total-scope relationship |
| Scope description | What is included and explicitly excluded |
| Deliverable and exit criteria | Observable output and acceptance condition |
| Owner and contributors | Accountable role and supporting roles |
| Dependencies and assumptions | Inputs required, external links, planning assumptions |
| Estimate basis and status | Effort, duration, cost range and confidence if estimated |
| Links | Requirements, risks, quality checks, and change records |

## Traceability example (illustrative)

Objective `OBJ-02` (reduce close cycle by two days) links to `REQ-014` (monthly report performance), which links to WBS `1.3.2 Report generation engine`, deliverable `D-1.3.2`, verification test `T-014`, and acceptance owner `Finance Controller`. A later request for a new dashboard is recorded as `CR-007` rather than added directly to WBS `1.3`.
