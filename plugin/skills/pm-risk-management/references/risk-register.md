# Risk Register and Assessment

## Risk statement and fields

Write each item as cause -> uncertain event -> effect on an objective, for example: "Because the vendor API sandbox is unavailable until April, integration testing may start late, delaying the milestone by up to two weeks."

| Field | Content |
|---|---|
| ID and version | Stable identifier and update version or date |
| Type and category | Risk or opportunity, RBS category, linked objective and WBS |
| Statement | Cause, uncertain event, and effect in one concise statement |
| Probability and impact | Calibrated label or numeric value with scale definition and rationale |
| Score and priority | Combined rating using the agreed matrix; high items reviewed first |
| Proximity and velocity | When it may occur and how quickly impact would appear |
| Owner and response owner | Person or role accountable for monitoring and action |
| Response, trigger, fallback | Planned action, observable trigger, and contingency if triggered |
| Residual risk | Rating after planned response takes effect |
| Status and review | Open, monitoring, triggered, closed, or accepted; last and next review date |

## Scales and calibration

- Define probability and impact levels with observable criteria for the project; avoid vague labels without definitions.
- Impact can be assessed separately for scope, schedule, cost, quality, safety, compliance, and benefits; use the highest relevant dimension or a weighted rule stated in advance.
- Use a probability-impact matrix consistently; record the score calculation and tolerances for escalation.
- Qualitative assessment is acceptable when data is thin; use ranges and confidence for quantitative estimates and avoid implying precision that inputs cannot support.
- Consider both threats and opportunities; record missed opportunity as a benefit or performance risk where relevant.

## Example (illustrative)

`RSK-006` (threat, supplier): "Because only one qualified engineer is available for data mapping in May, mapping may slip three days, delaying migration by up to one week." Probability `Medium`, schedule impact `High`, score `15`, owner `Data Migration Lead`, response `mitigate` by cross-training a second engineer by `2026-04-20`, trigger "second engineer unavailable at readiness review", residual `Medium/Low`, contingency `2,000 [estimate]` for weekend support.
