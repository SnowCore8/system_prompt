# Concurrency Testing

This file defines the means of exposing concurrency defects with race detectors, stress testing, and model checking, and their evidence boundaries, avoiding misjudging concurrency correctness from an ordinary passing test. After completion, confirm that detector output and coverage gaps are recorded and that a stress-test failure is reproducible.

Concurrency defects are probabilistic: the same interleaving passes this time and crashes next time; an ordinary test does not explore interleavings and cannot prove concurrency correctness; this file defines the means of exposing races in tests and their boundaries.

## Rules

- Tests involving shared state must enable the detector in languages where a runtime race detector is available: Go uses `go test -race`, C/C++ use ThreadSanitizer, and Rust uses runtime detectors such as ThreadSanitizer when available; Miri is only a dynamic undefined-behavior check for constrained paths and cannot replace a runtime detector.
- When the detector is unavailable or cannot cover the target paths, substitute stress testing, model checking, static tools, and review, and record the reason and coverage gap; when the detector has not run, **do not claim that no data race exists**.
- Stress testing raises interleaving coverage: run the same operation concurrently for many iterations, with varied thread counts and random scheduling; a random failure must print the seed and inputs.
- Determinism must come from injection, not chance: inject delays, fences, and barriers at key points, or record and replay scheduling, so failures are reproducible.
- Complex lock orders or protocols must be supplemented with model checking such as Loom or TLA+ when the tools and models are available; conclusions are limited to the modeled scope and finite state space; when modeling is impossible or the tool is unavailable, record the coverage gap and substitute stress testing, static checks, and review.
- A failing concurrency test is a defect, not noise; a flaky test caused by a production race must be fixed as a defect; **do not retry or skip it**.

## Judgments and boundaries

- A detector only covers executed interleavings; a pass is not correctness, only a proof of that execution history.
- A passing detector is not sufficient proof; uncovered interleavings must be stated and coverage expanded with stress testing and model checking.
- Using "the test passed" as proof of concurrency correctness is unacceptable; stabilizing timing with sleep is equally invalid.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | Run `go test -race` in CI | Races are detected at runtime |
| Bad | Concurrency tests run only in ordinary mode | Races are not detected |
| Good | Raise interleaving coverage with stress testing | Probabilistic races are more likely to be detected |
| Bad | Run a concurrency path only once | A probabilistic race goes undetected |
| Good | Inject delays so the failure is reproducible | Timing is controllable and the failure is replayable |
| Bad | Stabilize timing with sleep | Timing is still uncertain |
| Bad | A random failure prints no seed or inputs | The failure cannot be reproduced |

## Boundary cases

- When the detector is unavailable or does not cover the target paths, record the reason and coverage gap and mark it unverified; do not treat a passing test as concurrency correctness.
- When a model checking model cannot be built, record out-of-scope state and substitute evidence; do not extrapolate conclusions to unmodeled paths.
