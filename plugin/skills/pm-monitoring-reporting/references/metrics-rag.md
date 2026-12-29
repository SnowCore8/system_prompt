# Metrics, Variance, and RAG Status

## Measurement definitions

| Dimension | Example measures | Evidence and caution |
|---|---|---|
| Scope and delivery | Accepted deliverables, milestone attainment, requirement coverage, change volume | Acceptance records and baseline mapping; do not count activity as delivered scope |
| Schedule | Milestone variance, critical-path float, forecast finish range, SPI | Baseline and status date; SPI alone can mask critical-path risk |
| Cost | Budget variance, CPI, EAC, VAC, committed cost, funding status | Same currency/period and cost basis; separate commitments from actuals |
| Quality | Acceptance pass rate, critical defects, escaped defects, rework, audit findings | Objective evidence; sampling limits and open CAPA |
| Risk and issues | Exposure trend, high risks without response, aging issues, overdue actions | Register review and trigger status; not a count without severity |
| Resources | Capacity gaps, key-person risk, turnover or workload indicators | Privacy and aggregation; avoid individual surveillance metrics |
| Benefits | Leading and lagging indicator values against target | Benefit owner and measurement method; outputs are not benefits |

## RAG thresholds

- Define thresholds before reporting, for example Green: within tolerance with evidence; Amber: material variance or risk with an approved or viable recovery path; Red: tolerance breached or objective seriously threatened, requiring governance action.
- RAG is based on the worst material dimension or an explicit aggregation rule, not on an average that hides failure. State the rule if the overall status differs from a component.
- A recovery plan does not automatically make a Red item Amber; Amber requires credible, owned, resourced recovery with a date and evidence.
- Distinguish overall project status from confidence in the forecast; a Green project can carry creeping schedule uncertainty that should be disclosed separately.
- Recheck color when baseline or scope changes; compare actuals to the approved baseline, not a moving target.

## Data quality rules

- Record status date, time zone, source system or artifact, and owner for each metric; reconcile contradictory numbers before publication.
- Never guess a missing value; show unavailable, last verified value with date, or a clearly labeled estimate with range.
- Use consistent rounding and units; do not mix percentages and counts without labels.
- Validate trend claims with enough periods and context; explain the driver rather than only direction.
- If an earned value basis is unreliable, do not report CPI/SPI as fact; use an alternative transparent measure and state why.

## Example (illustrative)

At status date `2026-04-30`, the project reports Amber because the vendor API milestone slipped 6 working days against a 5-day tolerance, while cost remains within tolerance (CPI 0.98) and quality acceptance is complete for two of three releases. The recovery plan adds weekend test capacity with sponsor approval pending; overall is Amber because a viable recovery path exists, with the approval and critical-path risk stated.
