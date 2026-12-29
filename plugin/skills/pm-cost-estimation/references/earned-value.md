# Earned Value Analysis

## Required inputs and formula

| Metric | Formula | Meaning |
|---|---|---|
| Schedule variance (SV) | EV - PV | Positive means ahead of planned value; negative means behind |
| Cost variance (CV) | EV - AC | Positive means under budget for work performed; negative means over |
| Schedule performance index (SPI) | EV / PV | Below 1 indicates slower progress than planned; interpret with critical path |
| Cost performance index (CPI) | EV / AC | Below 1 indicates higher cost than earned value |
| Estimate at completion (EAC) | BAC / CPI | Forecast when current cost efficiency continues; state assumption |
| Estimate to complete (ETC) | EAC - AC | Forecast remaining cost |
| Variance at completion (VAC) | BAC - EAC | Positive means forecast under budget; negative means forecast over |
| To-complete performance index (TCPI) | (BAC - EV) / (BAC - AC) | Efficiency needed to finish within BAC; denominator must be positive |

## Data quality and interpretation

- PV, EV, AC, and BAC must use the same scope, baseline, currency, and status date; never combine inconsistent periods.
- Earned value requires objective progress rules or accepted deliverables; percent-complete opinions without a fixed rule distort EV.
- SPI can look healthy while critical-path work slips; read it with schedule float, milestones, and forecast dates.
- CPI can be distorted by timing of invoices or accruals; state the actual-cost basis and whether commitments are included.
- EVM is a trend and forecasting aid, not a substitute for root-cause analysis; interpret variances with scope, quality, risk, and supplier context.
- CPI near zero in the formula is invalid; report the gap instead of dividing by zero.

## Calculator

Run the packaged deterministic calculator with numeric inputs:

```bash
node scripts/evm.mjs --pv 400 --ev 350 --ac 380 --bac 1000
```

The script prints JSON containing the input values and rounded metrics, flags invalid inputs with exit code 2, and treats zero denominators as unavailable (`null`) rather than infinity. Use the result to support the narrative, and state the assumptions behind EAC and forecasts.

## Example (illustrative)

At status date `2026-03-31`, PV is `400`, EV `350`, AC `380`, BAC `1000` (same currency unit, thousands). SV is `-50`, CV is `-30`, SPI `0.875`, CPI `0.921`, EAC forecast `1085.71` if cost efficiency persists, and VAC `-85.71`. The report states the critical-path driver and the corrective-action options separately from the index.
