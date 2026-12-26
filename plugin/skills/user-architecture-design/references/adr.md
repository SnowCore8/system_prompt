# Architecture Decision Record

This file defines when to write an ADR, the MADR structure, and the decision lifecycle, avoiding decisions staying only in discussions or accepted records being rewritten and diverging from the implementation. After completion, confirm that every ADR has complete elements, its status matches the implementation, and old-new links are traceable.

## When to write

- An ADR (Architecture Decision Record) turns architecture decisions from "defaults in someone's memory" into authoritative evidence in the repository.
- Write an ADR when adopting or replacing core technology, dividing or merging boundaries, changing layering or dependency direction, introducing or removing abstractions, or determining a data-flow main path.
- Do not write ADRs for everyday features and pure style choices.

## Content and lifecycle

- The template must adopt MADR 4.0.0: context, decision, consequences, and alternatives are required elements; the decision must be stated in decidable language, and alternatives must state the reason for rejection.
- Each ADR must correspond to one decision and be named by sequence number; **the body of an accepted ADR decision is never modified**, and when a decision changes, a new ADR must be written marking the supersession relationship.
- New or overturning ADRs must be introduced as one reviewable change, landing in the same batch as the code; dependency-graph changes must attach the source-file diff; **rendered images must not substitute for source files**.
- When an ADR stays in proposed status but the change is already implemented, it **counts as divergence**: the ADR must be written back or the implementation rolled back.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | Write "gateway interface isolation, dependency inversion" as a new ADR and link the code change | Discussions expire; an ADR is citable authoritative evidence |
| Bad | The decision exists only in one discussion | No record to check, and later implementations each interpret it |
| Boundary | Write a new decision as a new file marking supersession of the old one, keeping the old body | Records stay traceable; historical decisions are not rewritten |

## Boundary cases

- When it cannot be confirmed whether a decision is accepted or overturned, verify against the current state and mark the evidence; when verification is impossible, write a new ADR explaining it, **and do not rewrite the body of the old decision**.
- When no ADR template or directory exists, follow the repository's existing convention; when none exists, record the intended location and template and mark the assumption.
