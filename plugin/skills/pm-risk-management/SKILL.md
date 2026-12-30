---
name: pm-risk-management
description: Identifies, analyzes, prioritizes, and responds to project risks and opportunities with owners, triggers, reserves, and review cadence. Use when running risk workshops or updating the risk register. Outputs RAID entries, response plans, and escalations. Not used for issues or change approval.
---

# Risk and Opportunity Management

Manage uncertainty explicitly by identifying risks and opportunities, assessing them consistently, planning responses and triggers, and reviewing the risk position at governance points. The approach aligns with PMBOK 7 uncertainty and planning domains, PRINCE2 7 risk theme, ISO 31000 risk management principles, and ISO 21500 risk concepts.

## Input requirements

- Project objectives, baselines, WBS, schedule, cost, quality thresholds, benefits targets, and governance risk appetite or tolerances.
- Stakeholder concerns, historical lessons, incident or issue trends, supplier and external environment information, and assumptions or dependencies.
- Existing risk register, RAID log, response plans, trigger status, and contingency reserve balances.
- Uncertainty data where available: ranges, probabilities, historical frequency, sensitivity drivers, and expert judgment.
- Missing calibration or appetite: use a clearly labeled draft scale and provisional thresholds, continue the register and responses, and prepare a hard-gate decision packet only when risk acceptance above tolerance requires approval; never ask a non-gate question and do not invent precise probabilities.

## Execution steps

1. Define the risk management approach: risk breakdown structure or categories, probability and impact scales, risk appetite and tolerance, owner responsibilities, review cadence, and escalation thresholds.
2. Identify risks and opportunities using structured prompts across objectives, technical, schedule, cost, resource, supplier, legal, security, stakeholder, and benefits domains; phrase as cause-event-effect and keep opportunities as positive uncertainty too.
3. Analyze qualitatively with probability, impact, proximity, velocity, and detectability as appropriate; use quantitative analysis such as expected monetary value or sensitivity when data quality supports it and state assumptions.
4. Prioritize items against appetite and thresholds; assign a risk owner accountable for response and review, and link affected WBS, schedule, cost, and objectives.
5. Plan responses: avoid, mitigate, transfer, accept, escalate for threats; exploit, enhance, share, accept, or escalate for opportunities; define actions, trigger, fallback, contingency, residual risk, and secondary risk.
6. Coordinate contingency reserve recommendations and response dependencies with cost, schedule, procurement, and quality planning; record the basis rather than padding estimates.
7. Maintain the RAID risk and opportunity register with status, last review, triggers, and links; distinguish risks from issues and assumptions.
8. Review the risk position at each cadence and stage gate; monitor triggers, escalate risks above tolerance with a decision packet, convert occurring risks into issues, and capture lessons.

## Output format

- Risk management plan: categories, scales, appetite or tolerance, roles, cadence, escalation, and reporting format.
- Risk and opportunity register with ID, statement, cause, effect, category, probability, impact, score, owner, response, trigger, status, and review date.
- Response and trigger plans linked to schedule, cost, quality, procurement, or benefits actions; contingency and reserve recommendations.
- Risk report: top risks and opportunities, movement since last review, exposure trend, overdue responses, escalated decision packets, and waiting-on items.

## Boundaries and error handling

- Do not fabricate probabilities, impacts, financial exposures, or expert consensus; use qualitative labels with defined scales or show ranges and assumptions.
- Do not treat an occurred risk as a future risk; convert it into an issue with an owner and resolution action while preserving the link.
- Do not accept or escalate a risk beyond the owner authority; state the required approver and the consequence of inaction.
- Do not confuse risk management with issue resolution or change approval; use the linked skills for advice and execution.
- Do not produce a one-time list; state the review cadence, trigger owner, and current status. If no risks are recorded, state the review scope and why that is credible.

## References

- [references/risk-register.md](references/risk-register.md): read when designing the risk register, scoring scales, and risk identification statements.
- [references/responses-and-triggers.md](references/responses-and-triggers.md): read when planning responses, triggers, contingency, and risk reviews or escalation.
