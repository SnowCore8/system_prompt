# Change Request and Impact Analysis

## Change request fields

| Field | Content |
|---|---|
| ID and title | Unique identifier and concise description of the requested change |
| Requester and date | Source, role, date received, and business or technical sponsor |
| Rationale | Problem, opportunity, or obligation driving the change |
| Proposed change | Specific alteration and affected deliverables or baselines |
| Scope impact | Requirements, WBS, deliverables, acceptance criteria, exclusions, and traceability |
| Schedule impact | Activities, critical path, milestones, dependencies, float, and forecast dates |
| Cost and resource impact | One-time and recurring cost, budget or reserve use, staffing, and funding timing |
| Quality and risk impact | Acceptance, testing, defects, residual risk, secondary risks, and compliance |
| Other impacts | Benefits, contracts, regulatory obligations, operations, security, and stakeholder commitments |
| Options | Reject, defer, modify, or approve with conditions; rationale and recommendation |
| Authority and decision | Approver or board, quorum or delegation, decision, date, conditions, and version updates |
| Decision packet | Recommended option and rationale, alternatives, prepared draft or record, decision owner, needed-by date, consequence of delay, and exact declarative approval wording |

## Impact analysis rules

- Analyze the change against the current approved baseline and forecast, labeling the reference date and version.
- For data gaps, state explicit assumptions, record provisional decisions, and complete a labeled draft analysis; when a fact crosses a hard approval boundary, prepare a prefilled decision packet with a recommended default instead of asking an open question.
- While approval is pending, continue all reversible analysis, draft records, options, and recovery plans; record the blocked approval in the waiting-on register with a follow-up date or trigger.
- Include downstream and cross-team effects; draft impact requests for affected owners and continue with labeled assumptions and waiting-on entries; do not turn missing owner input into a question to the user.
- Distinguish effort to analyze or implement from the value of the change; a low-cost change can still be harmful to scope or risk.
- For urgent regulatory or safety changes, apply the approved emergency process, document evidence, and obtain retrospective approval within the stated window.
- Record rejected requests with reasons and revisit only through a new request or approved decision.

## Example (illustrative)

`CR-012` requests an additional export format for the finance report. Scope adds one report variant; schedule adds 4 days on a non-critical path; cost adds `CNY 18,000 [estimate]`; risk of interface regression rises from Low to Medium; benefits are convenience only. Options: defer to phase 2 (recommended pending sponsor decision) or approve with schedule relief elsewhere. The decision record must name the sponsor's delegate; the project manager cannot approve baseline cost growth. The decision packet recommends deferral with prepared draft records, and all analysis continues while the sponsor decision is pending, tracked in the waiting-on register.
