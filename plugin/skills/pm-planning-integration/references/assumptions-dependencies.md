# Assumptions, Constraints, and Dependencies

## Register fields

| Field | Content |
|---|---|
| ID and type | Assumption, constraint, dependency, or decision needing validation |
| Statement | Clear statement of what is assumed, constrained, or required from whom |
| Source and owner | Origin, accountable owner, and responsible action owner |
| Impact if false or late | Effect on scope, schedule, cost, quality, risk, or benefits |
| Validation or commitment | How and when it will be confirmed; evidence or agreement reference |
| Required-by date and status | Date needed, current status, trigger, and escalation path |
| Links | WBS, risk, issue, change, schedule, contract, or stakeholder records |

## Validation and management

- Assumptions are statements treated as true for planning without proof; assign an owner, validation action, and due date, especially for high-impact items.
- Constraints are limits that cannot be changed freely, such as regulatory deadlines, fixed funding, technology standards, or contractual terms; verify their source and flexibility.
- Dependencies include internal teams, external organizations, vendors, facilities, approvals, and data; record provider, consumer, deliverable, need date, and commitment status.
- Distinguish a dependency commitment from a stakeholder hope; unconfirmed dependencies are assumptions or risks until evidenced.
- For reversible gaps, use explicit, labeled assumptions to keep planning and drafting moving; record validation actions and follow-up dates instead of waiting.
- When an assumption is invalidated, update affected baselines and plans through change control; do not silently recalculate commitments.
- When a dependency is late or threatened, record an issue, assess schedule, cost, risk, and benefit impact, and keep parallel work moving; escalate with options and track it in the waiting-on register with follow-up date or trigger.

## Example (illustrative)

`ASM-003`: "The finance data owner will provide masked test data by 2026-04-12 [assumption]"; owner `Data Owner`, validation by `2026-04-05`, impact if false: integration testing delayed 5 working days. `DEP-007`: "Identity platform team provides SSO configuration [dependency]"; provider `Identity Team`, consumer `Portal Project`, needed by `2026-05-02`, status `unconfirmed`; escalated to the architecture forum with a fallback manual login option.
