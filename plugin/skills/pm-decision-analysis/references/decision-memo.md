# Decision Memo, Log, and Escalation

## Decision memo structure

| Section | Content |
|---|---|
| Decision requested | One clear sentence and the decision owner |
| Background and constraints | Why the decision is needed now, scope, deadlines, and constraints |
| Options considered | Viable options including status quo, with key evidence |
| Evaluation | Criteria, weights, scores, costs, benefits, risks, and sensitivity |
| Recommendation | Preferred option, rationale, conditions, and key trade-offs |
| Risks and mitigations | Material risks, dependencies, and how they are managed |
| Dissent or unresolved items | Disagreements, unresolved assumptions, and evidence gaps |
| Decision and record | Decision, owner, date, conditions, review trigger, and communication plan |

## Decision packet, provisional decision, and waiting-on fields

- Decision packet: ID, decision needed, recommended default and rationale, alternatives and trade-offs, prepared draft or record, decision owner, needed-by date, consequence of delay, and exact declarative approval wording; the packet must be ready for a one-line approval and never phrased as an open question.
- Provisional decision record: status `provisional`, chosen option, rationale, assumptions, reversibility, review trigger, and evidence that would reverse it; keep it distinct from an approved decision.
- Waiting-on entry: person or body awaited, blocked item, work continuing in parallel, follow-up date or trigger, and escalation path.

## Decision log fields

- ID, date, decision statement, context or link to memo, decision owner and approvers, status (proposed, provisional, approved, rejected, deferred), conditions, effective date, and review date.
- Related change, risk, issue, baseline, contract, or stakeholder commitment; version and superseded decisions.
- Do not record a decision as approved without an identifiable owner and evidence; draft or pending status is explicit.

## Escalation request

- State situation, decision needed, why it cannot be resolved at the current level, recommended default and rationale, alternatives with trade-offs, prepared draft or record, decision owner, needed-by date, consequence of delay, and exact approval wording.
- Provide only the evidence needed for the decision and link to detail; preserve confidentiality and share only with authorized recipients.
- If a decision is urgent, state the interim safety or containment action and whether it is reversible.

## Example (illustrative)

`DEC-018` requests approval to select Option B, with budget ceiling `CNY 560,000 [estimate]`, condition that design review passes by `2026-06-12`, and review trigger if vendor onboarding slips beyond 10 working days. Sponsor decision recorded `approved` on `2026-05-08`; minority concern about operational readiness is noted with a mitigation owner. The decision is linked to `CR-004` and `RSK-011`. While approval was pending, option analysis and the draft change record continued, and a waiting-on entry named the sponsor with follow-up on `2026-05-06`.
