# Framework Choice and Change

This file defines option comparison, one-shot switching, rollback paths, and compatibility windows, avoiding replacements without a rollback plan locking in module division or becoming impossible to roll back. After completion, confirm that before replacement there is an ADR comparing at least two options and an executable rollback path.

## Choice

- Before introducing or replacing a core framework, compare at least two options (including keeping the status quo), stating each option's constraints, costs, and exit method.
- Core framework choice, version strategy, and replacement decisions must be written into an ADR.
- A framework is a volatile outer layer; abstractions must be oriented to own needs, not framework types.

## Replacement and coexistence

- Replacement defaults to a one-shot switch; **a replacement without a rollback path must not begin**, where a rollback path means version or deployment rollback and backup restore, not keeping the old implementation or a dual-track path.
- Before replacement, rollback trigger conditions must be made explicit; on failure, roll back per the plan, not decided on the spot.
- A migration must end with deleting the old implementation and compatibility layer.
- **Only when the user explicitly requests backward compatibility**, adopt stepwise migration, a parallel window, or dual writing per the global "No backward compatibility by default" rule; migration steps, verification method, and removal conditions must be written into the plan and cleaned up when due.
- **Long-term coexistence forks behavior and expands the attack surface.**

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | Abstractions defined by business needs; framework implemented in the outer layer | Changing the framework affects only the outer layer |
| Bad | The whole repository's types are skeletoned on framework types | Changing the framework requires rewriting everything |
| Boundary | When the user explicitly requests backward compatibility, migrate stepwise with a stated deadline | Keep the migration window only when compatibility is explicitly requested |

## Boundary cases

- When it cannot be confirmed whether a rollback path or trigger conditions exist, **do not begin replacement**; complete the plan first.
- When it cannot be confirmed whether the user requests backward compatibility, treat it as a one-shot switch per the global "No backward compatibility by default" rule and mark the assumption in the delivery.
- When an option's constraints or costs cannot be assessed, record the unknown and mark it unverified; do not omit the option.
