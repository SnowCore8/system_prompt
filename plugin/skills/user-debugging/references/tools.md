# Debugging Tool Discipline

This file defines the applicable scope and cleanup requirements for the three tool categories, avoiding out-of-scope tool use drowning key signals or answering the wrong question. After completion, confirm the committed diff has no temporary logs or breakpoints and tool use corresponds to an explicit hypothesis.

Logs, debuggers, and profilers each have an applicable scope; exceeding it drowns signals or answers the wrong question.

## Rules

- Temporary diagnostic logs must be removed after use and must not enter the commit; log structure, levels, and turn-off capability belong to `user-code-style`.
- The debugger is for verifying hypotheses and checking state; **it must not replace reasoning**; do not leave breakpoints in the code.
- A profiler only answers "where it is slow and where memory goes", not correctness questions; performance profiling belongs to `user-performance`.
- Reproducing and reasoning about concurrency races is governed by `user-concurrency`; this skill only provides the general reproduction and bisection methods.

## Judgments and boundaries

- Tool choice: suspect wrong state, verify the hypothesis with a debugger; suspect path scope, bisect with logs and instrumentation; suspect slowness, use a profiler.
- Masking a defect with retry or ignoring it is not a fix; the failure must be recorded and located per this process; retry is only for confirmed infrastructure errors.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | Proposing a hypothesis first, then verifying with the debugger | The tool serves hypothesis verification |
| Bad | Replacing reasoning with step-through tracing | Only observing the symptom, no root cause hypothesis formed |
| Good | Structured, leveled, turn-off-able temporary logs | Key clues are not drowned |
| Bad | Noise logs drowning key clues | The signal is invisible and the system is slowed |
| Bad | Masking a defect with retry or ignoring it | The root cause is untreated and the defect reappears elsewhere |

## Boundary cases

- When it cannot be determined whether the problem is state, path, or performance, first narrow the scope with a minimal reproduction before choosing a tool, and mark the current hypothesis.
- When a temporary log or breakpoint cannot be removed, do not commit; disclose the location, reason, and uncommitted state in the delivery note.
