---
name: pm-issue-change-control
description: Manages project issues, escalations, and integrated change control with impact analysis, approval records, and baseline updates. Use when handling a change request or unresolved issue. Outputs issue log, change request, and decision record. Not used for risk response planning or vendor negotiation.
---

# Issue Management and Integrated Change Control

Resolve issues with accountable ownership and control changes to approved baselines through integrated impact analysis and authorized decisions. The approach aligns with PMBOK 7 project work and planning domains, PRINCE2 7 change and progress themes, ISO 21500 change control, and configuration management practice.

## Input requirements

- Issue or change request description, source, requester, date, context, urgency, and any proposed solution or deadline.
- Affected baselines, plans, contracts, requirements, acceptance criteria, risks, dependencies, and current performance data.
- Governance rules: approval authority, change board membership or delegation, thresholds, emergency-change procedure, and required documentation.
- Related records such as risk register entries, defect records, stakeholder commitments, decision log items, and vendor correspondence.
- Missing information: record the gap and mark impact as unverified; state assumptions, record provisional decisions, and complete a draft impact analysis instead of stopping; never ask the user a non-gate question and never invent approvals.

## Execution steps

1. Classify the record: issue (occurred problem), change request (alteration to approved scope, schedule, cost, quality, or benefits), action, or decision; assign a unique ID, owner, status, and date.
2. For an issue, execute or draft reversible containment or workaround within task scope immediately, then define root cause where known, corrective action, escalation trigger, resolution owner, and target date; distinguish resolving the issue from approving any resulting change.
3. For a change request, perform integrated impact analysis across scope, requirements, schedule, critical path, cost, resources, quality, risk, compliance, contracts, and benefits; state assumptions and confidence.
4. Develop viable options including reject, defer, modify, or accept with conditions; compare impact, risk, reversibility, and recommendation; verify that the requested change is necessary and not already in scope; keep all analysis, draft records, and recovery plans ready while approval is pending.
5. Prepare a decision-ready packet for the authorized change authority or decision owner with recommended option, impact, prepared change record, exact declarative approval wording, needed-by date, and consequence of delay; verify delegation and quorum, and never self-approve a change or retroactively legitimize an unauthorized commitment.
6. Record the decision: approved, rejected, deferred, or conditionally approved, with approver, date, rationale, conditions, and any required risk acceptance; retain rejected and deferred items for audit.
7. For approved changes, update affected baselines, plans, contracts, registers, versions, and traceability; prepare owner confirmation requests and authorized stakeholder communications, and add actions with owner and due date.
8. Track issues and changes to closure: verify corrective action or implementation evidence, update status, maintain waiting-on entries with follow-up dates, escalate overdue decisions, and review aging and recurring patterns for lessons learned or systemic escalation.

## Output format

- Issue log: ID, description, impact, severity, owner, actions, escalation status, target date, and closure evidence.
- Change request and integrated impact assessment: requested change, rationale, scope, options, effects across all baselines, risks, recommendation, and attachments.
- Decision record and change log: authority, decision, conditions, approver, date, version updates, and communication status.
- Action tracker, waiting-on list, and escalation packets: owner, due date, status, decision needed by, recommended default, prepared draft or record, consequence of delay, and exact declarative approval wording.

## Boundaries and error handling

- Do not approve changes, accept risks, or commit budget/contracts beyond delegated authority; state who must decide and by when.
- Do not treat an urgent change as pre-approved; execute only within an authorized emergency procedure and complete retrospective documentation and approval.
- Do not make impact analysis a scope-only review; an apparently small change can affect schedule, cost, risk, quality, compliance, and benefits.
- Do not alter or backdate historical records; record corrections as new versions with reason and authorization.
- Do not resolve an issue by silently expanding scope or weakening acceptance criteria; route any baseline consequence through the change process.
- Do not stop unblocked analysis, reversible containment, or drafting while an approval is pending; present at most one consolidated approval block of three prefilled hard-gate decision packets and never ask a non-gate question.

## References

- [references/change-request.md](references/change-request.md): read when preparing a change request, impact analysis, and decision record.
- [references/issue-escalation.md](references/issue-escalation.md): read when logging, resolving, escalating, or closing issues.
