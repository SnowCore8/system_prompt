---
name: pm-schedule-planning
description: Builds an activity network, estimates, dependencies, milestones, critical path, and approved schedule baseline. Use when planning, compressing, or forecasting delivery dates. Outputs schedule model, basis, and range forecasts. Not used for budget rates, staffing decisions, or task supervision.
---

# Schedule Planning and Control

Create a realistic, dependency-aware schedule with an explicit basis, critical path, float, milestones, and forecasting method. The approach aligns with PMBOK 7 planning and delivery domains, PRINCE2 7 plans theme, ISO 21500 schedule management, and Agile Practice Guide forecasting for adaptive work.

## Input requirements

- Approved or draft scope, WBS, work packages, deliverable acceptance criteria, and known dependencies.
- Calendar assumptions, working days, holidays, time zones, resource availability or capacity constraints, and external commitments.
- Estimate inputs for effort and duration, historical productivity data, vendor lead times, approval cycles, and required milestones or deadlines.
- Risk, quality, procurement, and resource planning inputs that affect sequencing or duration.
- Missing inputs: label assumptions and ranges and continue drafting the schedule with scenarios; never ask the user a non-gate question, and do not convert an unvalidated target date into a committed schedule.

## Execution steps

1. Choose the scheduling method and granularity appropriate to the delivery approach: predictive critical path for defined scope, rolling-wave planning for uncertain work, or iteration cadence and forecast ranges for adaptive delivery.
2. Define the schedule model conventions: calendar, units, activity IDs, WBS mapping, milestones, progress measurement rules, status date, and version control.
3. Derive activities from work packages with clear outputs, owners, duration estimates, and predecessor or successor logic; include integration, review, approval, migration, and handover work.
4. Sequence activities with dependency types and lags, external dependencies, and constraints; check for loops, missing links, and calendar conflicts.
5. Estimate durations and effort with documented methods and uncertainty ranges; apply capacity checks and identify overload or resource conflicts with `pm-team-resource`.
6. Calculate the critical path, near-critical paths, float, and milestone confidence; test major schedule risks and constraints using range or scenario analysis.
7. Evaluate compression or recovery options such as fast tracking, crashing, scope trade-offs, or resequencing; document cost, quality, risk, and resource consequences and route changes for approval.
8. Set the schedule baseline after authorized review; define update cadence, progress collection, forecast rules, and variance thresholds; hand off to monitoring and cost planning.

## Output format

- Schedule model or activity table: ID, WBS link, activity, deliverable, owner, duration range, dependencies, start and finish, float, and status.
- Critical path and milestone summary: key path, near-critical paths, major milestones, external dependencies, and confidence notes.
- Basis of schedule: assumptions, calendars, estimate methods, historical data, constraints, excluded work, and version.
- Schedule baseline record with approval status and change history; forecast scenarios and recovery options where needed.

## Boundaries and error handling

- Do not assign people or commit staffing changes here; identify capacity assumptions and hand resourcing decisions to `pm-team-resource`.
- Do not set cost rates or budgets; provide schedule quantities and duration/effort ranges to `pm-cost-estimation`.
- Do not present a single-point end date as certain when estimates or dependencies are uncertain; show ranges, confidence, and key assumptions.
- Do not compress a schedule by silently removing quality activities, reviews, or contingency; record trade-offs and require approval for baseline changes.
- When logic is incomplete or calendars are unknown, mark the schedule draft, use labeled assumptions and range scenarios, record validation actions, and continue; never ask the user a non-gate question and never invent dates.

## References

- [references/schedule-baseline.md](references/schedule-baseline.md): read when building or reviewing the activity model, critical path, estimates, and baseline.
- [references/milestone-and-progress.md](references/milestone-and-progress.md): read when defining milestones, progress measurement, forecasts, and recovery options.
