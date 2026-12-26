# Bisection Location

This file defines the method of halving the scope step by step with git bisect, logs, breakpoints, or instrumentation, and the evidence recording, avoiding guessing through a bisection and leaving an unauditable location process. After completion, confirm the fix note contains the bisection steps and the excluded items of each step.

Bisection halves the defect scope step by step, leaving auditable evidence at every step.

## Rules

- Prefer locating the defect-introducing commit with git bisect: determine one known-good historical point and one bad point, and bisect automatically between them.
- When there is no runnable history, bisect with logs, breakpoints, or instrumentation: halve the suspect scope, insert assertions or logs, and confirm whether the defect lies in the left half or the right half.
- Every step must record "excluded items".
- Bisection may stop once the root cause is locatable; when the root cause is not in the code or bisection cannot continue, record the evidence and move to root cause analysis; converging to a single function or statement is not required.
- Before stepping with a debugger there must be a hypothesis: the debugger is for verifying "the state here does not match the hypothesis" and must not replace reasoning.

## Judgments and boundaries

- git bisect must state the decidable conditions of the "good" and "bad" reference points.
- The exclusion record of each step makes the location process reproducible; a guessed bisection without evidence cannot be audited by a reviewer.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | Record excluded items at every step | The location process is auditable |
| Bad | Bisecting by guesswork without evidence | The location process is not reproducible |
| Good | Converging to a locatable root cause before changing | The fix corresponds to the defect |
| Bad | Changing many places before the scope converges | The fix cannot be matched to the defect |
| Boundary | Attaching evidence and moving to root cause analysis when the root cause is not in the code | Bisection need not converge to a single statement |

## Boundary cases

- When the two comparable historical points "good" and "bad" cannot be determined, substitute logs and instrumentation for the bisection and record the reason; do not guess the introducing commit.
- When bisection cannot continue, record the excluded items and the stuck point, and move to root cause analysis.
