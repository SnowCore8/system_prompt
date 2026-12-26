# Root Cause Analysis

This file defines the root cause analysis method and the same-class path fix requirement, avoiding fixing only symptoms or patching input special cases so the defect reappears under another condition. After completion, confirm the fix note distinguishes the root cause from the trigger condition and lists the same-class paths fixed.

The root cause is the code defect that causes the defect; the trigger condition is the input that makes the defect manifest; fixing only the symptom lets the defect reappear under another condition.

## Rules

- Use "five whys" to press from the symptom to the root cause: after each answer, keep asking until landing on a code defect or data defect; stopping at some input special case is a trigger condition.
- The root cause and the trigger condition must be distinguished: the root cause of a division by zero is missing protection, and the trigger condition is a missing exchange rate; the fix must add the protection, not merely special-case the missing rate.
- When a second patch for the same problem fails again, stop patching and return to the location steps; the refactoring cost of a structural root cause is lower than stacking patches.
- Other trigger paths of the same root cause must be fixed together: fixing only the current entry and leaving same-class paths is patching by trigger point.
- For symptom-only fixes, the reason that the root cause cannot be fixed or fixing conditions are not yet available must be stated and recorded as a tracked item; a reversible mitigation within the task scope is implemented directly and disclosed in the delivery; when hitting a global critical decision point, obtain consent per the global authorization rules.

## Judgments and boundaries

- Beyond authorization, cost is the basis for requesting authorization or scheduling, not automatic release; **by default do not abandon the fix for compatibility** — backward compatibility is a constraint only when the user explicitly requires it.
- An unrecorded symptom-only fix counts as incomplete.
- When comparing multiple fix options for the same root cause, each option must target a different root cause hypothesis or implementation path; do not treat consecutively stacked patches as different options.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | Fix the division-by-zero protection and add a regression test | The root cause is missing protection |
| Bad | Only special-case the missing rate | The same defect reappears with another currency |
| Good | Returning to root cause location as soon as the second patch fails | Avoids masking the root cause |
| Bad | Continuously stacking patches | Cost rises and the root cause remains |
| Good | Recording the reason and tracking when fixing only the symptom | The tracked item stays traceable |
| Bad | Swallowing the exception and treating it as fixed | The defect is hidden and reappears elsewhere |

## Boundary cases

- When it cannot be judged whether a path shares the root cause, first list the trigger paths and verify them one by one, marking assumptions; do not miss same-class paths.
- When the root cause cannot be fixed or conditions are not yet available, record the reason and the tracked item; do not swallow the exception and pass it off as fixed.
