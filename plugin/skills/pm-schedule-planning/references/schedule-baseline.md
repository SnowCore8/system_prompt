# Schedule Baseline Construction

## Activity data fields

| Field | Content |
|---|---|
| Activity ID and WBS | Stable identifier linked to the WBS work package |
| Activity and output | Action-oriented description and tangible output or decision |
| Duration and effort | Estimate with unit, range, method, and confidence |
| Predecessors and successors | Dependency type, lag or lead, and rationale |
| Calendar and constraints | Working calendar, time zone, imposed date constraints, and approval source |
| Owner and support | Accountable role and required contributors or vendors |
| Acceptance or exit | Completion condition used for progress measurement |
| Risk and assumption links | Related register IDs and assumptions affecting duration |

## Critical path method

- Build the network using finish-to-start, start-to-start, finish-to-finish, and start-to-finish links only where the relationship is real; record lags explicitly.
- Perform a forward pass to calculate early start and finish, and a backward pass to calculate late start and finish; total float is late finish minus early finish.
- The critical path has the smallest total float, usually zero; near-critical paths have low float and deserve attention because small changes can shift the critical path.
- Recalculate the model after logic, calendar, or estimate changes; do not manually overwrite calculated dates without recording the reason.

## Estimation and compression

- Use analogous, parametric, three-point, or historical productivity estimates according to data quality; record the basis and range.
- Three-point estimate formula: expected duration = (optimistic + 4 × most likely + pessimistic) / 6; use the range for risk discussion, not just the mean.
- Fast tracking overlaps activities and increases rework risk; crashing adds resources or cost and may reduce efficiency. Assess both against cost, quality, risk, and resource availability before proposing.
- Resource leveling may extend the schedule; record the trade-off and approval if the baseline moves.

## Baseline quality checklist

- Every work package has activities, owners, exit criteria, and logical links; no dangling activities except agreed start and finish milestones.
- External dependencies have a named owner and required-by date.
- The schedule calendar matches the project and vendor calendars; holidays and time zones are handled.
- Milestones represent measurable outcomes or decisions, not percent-complete labels.
- The baseline carries a version, approver, status, and status date; changes follow `pm-issue-change-control`.
