---
name: pm-requirements-scope
description: Turns stakeholder needs into structured requirements, acceptance criteria, a scope statement, WBS, and verified scope baseline. Use when defining or controlling scope. Outputs registers, WBS dictionary, and traceability. Not used for technical design, schedule, or cost planning.
---

# Requirements and Scope Definition

Convert stakeholder needs and business objectives into verifiable requirements, a controlled scope boundary, and a deliverable-oriented work breakdown. The approach aligns with PMBOK 7 scope and stakeholder performance domains, ISO 21500 scope management, and iterative requirements practices for adaptive delivery.

## Input requirements

- Approved or draft charter with objectives, success measures, scope boundaries, and governance authority.
- Stakeholder needs, source documents, existing requirements, process descriptions, and applicable standards or regulations.
- Technical and operational feasibility inputs from specialists; constraints on delivery approach, acceptance, and transition.
- Existing requirement identifiers, prioritization rules, and change-control thresholds when the project is already underway.
- Missing inputs: record gaps, state explicit assumptions, and continue drafting requirements, scope, and WBS with validation actions; never ask the user a non-gate question, and do not invent requirements, acceptance thresholds, or regulatory obligations.

## Execution steps

1. Classify the request and establish the scope boundary: business, functional, non-functional, interface, data, transition, compliance, and quality requirements; assign stable unique identifiers and source.
2. Normalize each requirement for clarity, completeness, testability, feasibility, necessity, and priority using an agreed scheme such as MoSCoW; resolve duplicates, conflicts, and ambiguous terms.
3. Define acceptance criteria and verification methods for each requirement or deliverable; make criteria observable and separate acceptance from technical completion.
4. Write the scope statement with in-scope deliverables, explicit exclusions, assumptions, constraints, and dependencies; trace each objective to requirements and deliverables.
5. Decompose deliverables using the 100% rule into a deliverable-oriented WBS; create a WBS dictionary with work package scope, owner, exit criteria, and dependencies.
6. Associate requirements with WBS elements and acceptance activities; identify scope risks and unresolved decisions, and route baseline changes through `pm-issue-change-control`.
7. Prepare the scope baseline for accountable-owner approval: verify uniqueness, traceability, acceptance criteria, and version; mark approval status explicitly, prepare the hard-gate decision packet when sign-off is required, and hand off schedule and cost inputs.

## Output format

- Requirements register: ID, statement, type, source, rationale, priority, owner, acceptance criteria, verification method, status, and linked WBS or objective.
- Scope statement and acceptance criteria set with explicit in-scope and out-of-scope boundaries.
- WBS hierarchy and WBS dictionary with work package scope, owner, exit criteria, dependencies, and estimates status.
- Traceability matrix linking objective, requirement, WBS element, deliverable, acceptance, and change record.
- Scope baseline record with version, approver, approval date, and unresolved scope issues.

## Boundaries and error handling

- Do not choose technical architecture, tooling, or detailed design; identify the specialist decision needed and record it as a dependency.
- When acceptance criteria are missing or unverifiable, do not declare the scope baseline ready; list the gap, propose draft criteria as provisional, and prepare the hard-gate decision packet only when baseline approval is requested; never ask an open question.
- Do not silently remove or add requirements; route requested changes through change control and retain the rationale for rejected or deferred items.
- When requirements conflict, document the conflict, impact, and options; prepare one prefilled decision packet for the decision owner when the conflict crosses a hard approval boundary, and never ask an open question.
- Do not confuse effort estimates with commitments; mark ranges, assumptions, and confidence, and leave schedule and cost approval to their owners.

## References

- [references/requirements-and-acceptance.md](references/requirements-and-acceptance.md): read when eliciting, writing, prioritizing, or testing requirements and acceptance criteria.
- [references/wbs-guide.md](references/wbs-guide.md): read when creating or reviewing the WBS, WBS dictionary, and traceability.
