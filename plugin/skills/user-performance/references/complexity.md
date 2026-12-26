# Complexity Analysis

This file defines the order of complexity judgment and constant-factor optimization, avoiding local constant tuning masking an order-of-magnitude problem, or paying for nonexistent scalability in a constant-data-volume scenario. After completion, confirm the assessment gives the worst-case and common-case time and space big O, and the respective responsibilities of complexity and profiling are clear.

## Rules

- Judge scalability with big O: time and space complexity describe an algorithm's behavior as the input size grows; the difference among O(1), O(log n), O(n), O(n log n), and O(n²) is an order of magnitude.
- A complexity gap is a design problem and takes precedence over local optimization: tuning the constant factor of an O(n²) algorithm cannot save the collapse after data growth; replace the algorithm or data structure first, then talk about constant-factor optimization.
- Profiling locates the current hotspot and complexity judges future scalability: low complexity does not guarantee it is not slow now, and not slow now does not guarantee it will not collapse when the data doubles; **the two must not replace each other**.
- Constant-factor optimization is implemented only on hotspots: once the complexity is low enough, constant-factor optimization is meaningful only for profiling-confirmed hotspots.

## Judgment and boundaries

- Criterion: able to state the algorithm's worst-case and common-case time and space big O.
- When the data volume will grow, prioritize complexity over constants; when the data volume is constant, do not force a lower complexity.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | Replace an O(n²) nested loop with a hash or sort; when the data will grow, replace the algorithm first | Handle the order of magnitude first; do not pay for nonexistent scalability |
| Bad | Fine-tune loop unrolling on an O(n²); deciding which line to change by big O alone | Cannot save the collapse after data growth, and big O does not indicate the current hotspot |
| Boundary | Keep O(n²) for a small constant-volume table and record the reason | Matches the boundary of not forcing lower complexity when the data volume is constant |

## Boundary cases

- When the data-growth trend is unknown or a complete big O cannot be given, mark the assumption and unassessed items first; when still undecidable, state unverified in the delivery; **do not give only an average or assume a constant data volume**.
