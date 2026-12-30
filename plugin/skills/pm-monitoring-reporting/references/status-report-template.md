# Status Report and Health Review

## Executive status report structure

| Section | Content |
|---|---|
| Header | Project ID and name, reporting period and status date, author, version, distribution classification |
| Overall status | RAG with threshold evidence, one-paragraph summary of what changed, and decisions needed |
| Outcomes and milestones | Delivered or accepted outcomes, upcoming milestones, forecast dates, and confidence |
| Performance | Schedule, cost, scope, quality, resources, risks, issues, changes, and benefits against baseline |
| Exceptions | Variance, cause, impact, options, recommendation, owner, decision packet if required, and decision needed by |
| Forecast | End-date or phase forecast range, cost or benefit forecast, key assumptions and dependencies |
| Decision queue for the user | One consolidated hard-gate approval block of at most three prefilled items: decision needed, recommended default and rationale, prepared draft or record, owner, needed-by date, consequence of delay, and exact declarative approval wording |
| Next actions | What the digital human will advance without waiting, with owner, due date or trigger, and status; overdue items highlighted |
| Waiting-on | Who or what is awaited, blocked item, work continuing in parallel, follow-up date or trigger, and escalation path |
| Assumptions and data gaps | Assumptions used to proceed, missing or unverified information, impact on confidence, validation action and evidence owner |

## Audience tailoring

- Sponsor and steering body: outcomes, exceptions, decisions, forecast, and risk; detail is available by reference rather than pasted.
- Delivery leads and team: work, dependencies, blockers, quality, and near-term actions; use working-level detail.
- Vendors and external parties: contractual obligations, interfaces, acceptance, and agreed communication only; verify authority and confidentiality.
- Draft messages separately from approved distribution; do not send external communication without authorization.

## Project health review checklist

- Trace every reported Green or complete claim to acceptance, measurement, or decision evidence.
- Check baseline integrity: are scope, schedule, cost, quality, and benefits references current and approved?
- Review top risks and issues for owner, response, aging, and trigger status; verify no hidden critical dependency or unowned action.
- Verify cost and schedule forecasts use current remaining work and known constraints, not stale assumptions.
- Inspect change and decision logs for overdue approvals, unrecorded commitments, and baseline drift.
- Verify actions from prior reviews are closed with evidence or escalated; list open items with consequences.
- Check data gaps and contradictions; state confidence, assumptions used to proceed, and record validation actions and evidence owners without asking the user for data.
- Convert every finding into either an autonomous next action with owner and due date or a prefilled hard-gate decision packet; never ask a non-gate question, keep user decisions to the fewest material items, and track the rest in the waiting-on list.

## Example (illustrative)

`PRJ-2041` status `Amber`: `MS-04 vendor API sandbox` forecast `2026-05-15` against baseline `2026-05-06`, variance 6 working days, cause supplier environment delay; `RSK-006` response on track. Decision queue: funding for 2 extra test days, recommended approve within contingency reserve with draft approval attached, needed by `2026-05-04`, delay slips recovery by 3 days. Next actions: verify vendor environment plan by `2026-05-02`; draft supplier follow-up. Waiting-on: Sponsor decision; vendor productivity data for the past week unverified, assumption: prior weekly rate continues, validation action: obtain weekly vendor report through an approved channel.
