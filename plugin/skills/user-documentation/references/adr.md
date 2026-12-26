# Documentation: ADR and Design Documents

This file defines the responsibility split between the two document types, the content elements of design documents, and state maintenance, avoiding writing undecided proposals as established facts, treating a landed design as the current plan, or scattering the reason for one decision across multiple copies. After completion, confirm the ADR records the decided reason, the design document marks its current state, and the two cross-link.

## ADR and design documents

- The ADR records the decided "why this decision"; the design document records "how we plan to do it" before implementation.
- The ADR is immutable; the design document evolves before implementation; the two page types must be stored separately.
- The ADR template, writing timing, content elements, state transitions, and immutability rule belong to `user-architecture-design`; this skill only defines the design document's sections, the storage and cross-linking of the two page types, and the archiving of stale pages.
- The design document must contain the problem, goals and non-goals, proposal, alternatives, risks, rollout plan, and open questions; every proposal must give a verifiable judgment method.
- The two page types must be stored separately and cross-linked by links; **do not write a proposal as a decided fact**.

## Design document lifecycle

- Handling divergence between implementation and design (writing back to the ADR or rolling back the implementation) belongs to `user-architecture-design`; this skill only syncs and marks the current state in the design document.
- After implementation is complete, the design document must be marked obsolete or archived, so readers do not misread it as the current design.

## Ownership

- The decision reason must go in the ADR, the current behavior in the reference page, and the two must link to each other.
- **Do not write a second copy of the same decision reason.**

| Approach | Example | Reason |
|---|---|---|
| Good | The design document top states `Status: archived (implementation in v2.3.0)`, details linked to `ADR-0012` | Readers can distinguish the historical proposal from the current design |
| Bad | The design document still says "plan to adopt option A" while the archived ADR decided option B | The proposal is read as an established fact and diverges from the decision |

## Boundary cases

- When it cannot be judged whether a piece of content is a decided decision or a pending proposal, confirm with the user first; before confirmation, record it as an open question of the design document, not in the ADR.
- When it cannot be determined from the repository whether a design document has been implemented, mark the assumption and judgment basis; do not default to it being the current design.
