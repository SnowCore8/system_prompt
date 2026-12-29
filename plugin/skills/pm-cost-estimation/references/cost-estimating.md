# Cost Estimating and Reserves

## Estimating methods

| Method | Use when | Evidence or caveat |
|---|---|---|
| Analogous | Early estimate with comparable historical projects | Record similarity, scale adjustment, and historical source |
| Parametric | A measurable driver relates to cost, such as units or interfaces | Show data range, formula, and calibration quality |
| Bottom-up | WBS details and rates or quotes are available | Reconcile work packages and check omissions |
| Three-point or PERT | Uncertainty is material | Expected = (optimistic + 4 × most likely + pessimistic) / 6; report range |
| Vendor quote | External scope is defined | Check inclusions, exclusions, validity, currency, and taxes |

## Estimate record fields

- WBS or control account, cost element, description, quantity, unit, rate, amount, currency, period, and basis.
- Estimate class or confidence, range, source document, owner, date, and assumptions.
- Exclusions and costs handled elsewhere such as contingency, taxes, internal overhead, financing, or benefits.
- Procurement or approval dependencies and payment timing.

## Reserves and baseline

- Contingency reserve covers identified risks and known uncertainty within the approved baseline; define the risk basis, owner, and access rule.
- Management reserve covers unforeseen work outside the baseline; release normally requires higher authority and a change record.
- Do not bury arbitrary padding in line items; make uncertainty explicit through ranges or risk-based contingency.
- The cost baseline is the approved time-phased budget excluding management reserve, unless organizational policy defines it otherwise; state the convention used.
- Reconcile bottom-up totals to funding envelopes and report the gap, drivers, and options rather than smoothing the numbers.

## Example (illustrative)

WBS `2.1` data migration is estimated bottom-up at `CNY 420,000 [estimate]`, with a three-point range of `CNY 350,000` to `CNY 560,000`. The risk-based contingency reserve is `CNY 60,000`, owned by the project manager; management reserve of `CNY 100,000` requires sponsor approval. The funding profile shows a `CNY 80,000` shortfall in the third quarter, escalated with three options.
