---
name: pm-project-charter
description: Defines project purpose, business case, objectives, success measures, high-level scope, governance, and kickoff readiness. Use when starting or resetting a project. Outputs a charter, kickoff pack, and approval gaps. Not used for detailed schedule, cost, or requirements planning.
---

# Project Charter and Kickoff

Establish a project with an explicit mandate, measurable outcomes, governance, and informed authorization before detailed planning. The approach aligns with PMBOK 7 initiation and planning domains, PRINCE2 7 business case and organization themes, and ISO 21500 initiation; match the formality to project size, risk, and organizational policy.

## Input requirements

- Business need, opportunity, or problem statement, intended beneficiaries, and target outcomes.
- Sponsor, business owner, decision authority, funding envelope, and delivery deadline or target window if known.
- Known strategic, legal, regulatory, procurement, technical, and organizational constraints.
- Existing organizational governance rules, stage-gate expectations, and related projects or dependencies.
- Missing inputs: mark them `[assumption]`, record provisional decisions for reversible choices, and continue drafting the charter and kickoff pack now; never ask the user a non-gate question, and do not invent sponsor approval, funding, or benefit figures.

## Execution steps

1. Determine the request type and boundary: new project, phase, reset, or pre-initiation assessment; identify the sponsor or accountable owner and who can approve the charter.
2. State the problem or opportunity, the SMART objectives, and measurable success criteria with baseline and target values where available; separate output, outcome, and benefit.
3. Define high-level scope with in-scope items, explicit exclusions, key deliverables, major assumptions, constraints, and dependencies.
4. Summarize the business case and viable options with expected costs, benefits, risks, and rationale; load `pm-decision-analysis` when options are material or contested.
5. Define governance: sponsor, project manager or lead, steering body, stage gates, tolerances, escalation path, reporting cadence, and decision rights.
6. Identify initial stakeholders and the engagement path; load `pm-stakeholder-engagement` for detailed analysis.
7. Set the initial milestone view, funding envelope, and top risks; mark detailed baselines as pending the relevant planning skills.
8. Prepare the charter and kickoff pack with open decisions and approvals listed; verify that the charter is approved or clearly labeled draft before authorizing delivery work.

## Output format

- Project charter: purpose, objectives, success measures, scope boundaries, deliverables, assumptions, constraints, dependencies, business case summary, governance, authority, and approval block.
- Kickoff pack: agenda, attendee roles, ground rules, shared terminology, decisions requested, action list with owner and due date, and next steps.
- Approval and gap register: items awaiting approval or evidence, owner, impact of the gap, and status labeled approved, draft, or pending.
- Evidence labels for facts, assumptions, estimates, forecasts, and decisions whenever the distinction affects action.

## Boundaries and error handling

- Do not present a charter as approved without an identifiable authorized approver and recorded decision; label it draft or pending approval and state what is missing.
- When the sponsor or business owner is unknown, name the role and show the decision path; do not invent names or authority.
- If objectives conflict, benefits are unsupported, or the business case is negative or unclear, record the issue and escalate a decision packet instead of forcing a charter.
- Do not produce a detailed schedule, cost baseline, or requirements specification here; hand off the approved charter and gaps to the relevant skills.
- Do not fabricate funding, benefits, dates, or stakeholder commitments; keep estimates labeled and ranges visible.
- When the charter requires approval, prepare one prefilled hard-gate decision packet and continue all unblocked drafting; never ask an open question.

## References

- [references/charter-template.md](references/charter-template.md): read when drafting or reviewing a project charter and its approval block.
- [references/kickoff-checklist.md](references/kickoff-checklist.md): read when preparing a kickoff, confirming authorization, and recording decisions.
