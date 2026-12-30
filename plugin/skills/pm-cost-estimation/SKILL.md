---
name: pm-cost-estimation
description: Estimates and controls project costs with documented methods, reserves, cash-flow plans, and earned-value analysis. Use when budgeting, funding, or forecasting cost. Outputs cost baseline, EVM metrics, and assumptions. Not used for schedule logic, benefits valuation, or accounting advice.
---

# Cost Estimation and Budget Control

Build a defensible cost estimate and cost baseline, distinguish reserves from estimate error, plan funding timing, and evaluate cost performance with earned value where measurement is reliable. The approach aligns with PMBOK 7 planning and measurement domains, PRINCE2 7 business case and plans themes, ISO 21500 cost management, and accepted earned value practice.

## Input requirements

- Scope, WBS, schedule, resource requirements, and duration or effort estimates with their basis and confidence.
- Labor rates, vendor quotes, internal charge rates, infrastructure, licensing, travel, training, contingency policy, funding availability, and currency or tax assumptions.
- Historical project data, analogous estimates, parametric drivers, and organizational accounting or budget structures.
- Earned value inputs when tracking: planned value, earned value, actual cost, budget at completion, status date, and measurement basis.
- Missing inputs: label assumptions and ranges and continue drafting the estimate and baseline; never ask the user a non-gate question, and do not invent rates, quotes, or confirmed funding.

## Execution steps

1. Select and document estimating methods appropriate to data quality: analogous, parametric, bottom-up, three-point or PERT, vendor quote, or expert judgment; record accuracy range and confidence.
2. Estimate by WBS or control account across labor, materials, equipment, facilities, licensing, travel, training, procurement, and transition; normalize units, currency, date, contingency treatment, and exclusions.
3. Aggregate the cost estimate, calculate the cost baseline, and separate contingency reserve from management reserve with owners and usage rules; distinguish known unknowns from unknown unknowns.
4. Plan funding and cash-flow requirements by period; identify funding shortfalls, timing mismatches, approval thresholds, and currency exposure.
5. Identify key cost drivers and test sensitivity or scenarios; document assumptions, estimate range, excluded costs, and validation needs with finance or the cost owner.
6. When actuals and baseline data are reliable, apply the measurement rules in [references/earned-value.md](references/earned-value.md) and use [scripts/evm.mjs](scripts/evm.mjs) to compute variances, indices, and forecast cost; state the measurement basis and limitations.
7. Record the cost baseline version and approval status; route scope, schedule, or funding changes through `pm-issue-change-control` and hand off tracking data to monitoring.

## Output format

- Cost estimate and basis: WBS or control account, cost element, quantity, rate, amount, currency, period, method, range, and assumption or source.
- Cost baseline and reserves: total budget, contingency reserve, management reserve, owners, usage conditions, and approval status.
- Funding and cash-flow profile by period with shortfall or surplus flags and payment milestone dependencies.
- EVM summary when applicable: PV, EV, AC, BAC, SV, CV, SPI, CPI, EAC, ETC, VAC, TCPI, interpretation, and data-quality notes.

## Boundaries and error handling

- Do not provide accounting, tax, investment, or financial audit advice; flag specialist review where treatment is uncertain.
- Do not invent labor rates, vendor quotes, exchange rates, or budget approvals; label estimates as provisional and prepare the hard-gate approval decision packet for the accountable owner; never ask an open question.
- Do not use earned value when the measurement basis is unreliable or incomplete; state why and use an alternative transparent forecast.
- Do not approve spend, change funding, or commit a contract; identify the authorized approver and route commitments accordingly.
- Do not double-count costs across work packages, reserves, or vendor contracts; reconcile categories and record exclusions.

## References

- [references/cost-estimating.md](references/cost-estimating.md): read when choosing estimating methods, structuring the cost baseline, or setting reserves.
- [references/earned-value.md](references/earned-value.md): read when computing or interpreting earned value and forecasts.
- [scripts/evm.mjs](scripts/evm.mjs): run when reliable PV, EV, AC, and BAC inputs are available and deterministic EVM metrics are needed; requires Node.js 18+ and uses only the Node.js standard library; resolve from the loaded skill root and run `node scripts/evm.mjs --pv <value> --ev <value> --ac <value> --bac <value>`.
