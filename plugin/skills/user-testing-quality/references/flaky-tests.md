# Flaky Test Handling

This file defines the flaky-test judgment conditions, evidence preservation, isolation list, and measurement requirements, avoiding infinite retries normalizing failure into an acceptable state, or indefinite shelving after isolation. After completion, confirm every flaky test has complete evidence, isolation approval, a fix deadline, and an owner; when the deadline passes unfixed, escalate as a defect.

## Judgment and evidence

- Judgment condition: a test whose run results are inconsistent under the same commit and same configuration is a flaky test.
- Uncertainty introduced by time, order, network, or shared state is handled by the same judgment.
- Once the judgment holds, evidence must be preserved first; **do not retry** until the evidence is complete.
- The evidence list must contain logs, seed, environment snapshot, and scheduling order.
- Handling flow: isolate from the blocking suite and register it, obtaining explicit user consent or, per project convention, a named approval from a non-author of the change (with a single maintainer, the user approves).
- After isolation, a fix deadline must be assigned, an owner designated when the project has an owner mechanism, the root cause fixed, and the test re-admitted after stability is verified.
- Isolation does not equal a fix.

## List and measurement

- Isolation does not equal closing: isolated tests must stay on the flaky list, and an unfixed deadline must be escalated as a defect.
- The flaky rate and average fix duration must be measured.
- When the trend worsens, fix determinism first, then expand the suite.

| Approach | Example | Reason |
|---|---|---|
| Good | `checkout.spec.ts::applies coupon` gives different results on a second run; register seed `0x5f2a`, logs, environment snapshot, and deadline `2026-01-20`, with the user's named approval for isolation | Evidence and deadline are complete; the root cause can be located |
| Bad | After a failure, directly add 3 retries until it passes, and close the issue | Retries mask uncertainty as success |
| Boundary | The deadline has passed but the root cause is unfixed; escalate as a defect and re-evaluate the isolation approval | Indefinite shelving after isolation is not allowed |

## Boundary cases

- When it cannot be judged whether a failure is caused by a code defect or test uncertainty, record evidence as a flaky test first and evaluate isolation; **do not retry directly**.
- When evidence is incomplete or the approver is missing, mark the gap and require it to be filled; do not use a retry result as proof of stability.
