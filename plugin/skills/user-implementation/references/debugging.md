# Debugging Discipline

This file defines scene preservation, rollback, guessing loss-stopping, and commit connection, avoiding rolling back without preserving reproduction conditions and losing evidence, or masking a root cause with a speculative fix. After completion, confirm the defect has reproducible evidence preserved and the fix commit carries regression proof.

## Connection during the build

- The complete defect-diagnosis flow — defect report, reproduction, bisection location, root cause analysis, complete fix, and regression verification — is governed by `user-debugging`, whose four-step order "reproduce first, locate second, fix third, always verify" must not be skipped.
- This skill does not replicate `user-debugging`'s flow steps or criteria.
- When a defect is found during the build, record the defect and preserve the scene evidence first.
- When rolling back to the last runnable state, back up uncommitted changes first and obtain consent per the Global Agent Behavior Constraints before rolling back.
- When it cannot be reproduced and the cause requires guessing, **do not commit a speculative fix**; record the steps tried and continue completing the remaining executable tasks.
- A deterministic single-point defect may be fixed directly with a regression test added.
- A functional defect found during task execution that affects the goal may be committed in the same batch as this task, with the defect and verification stated in the commit note.
- When committing a fix separately, the regression evidence must be delivered with the fix commit.

| Approach | Example | Reason |
|---|---|---|
| Good | Converging to the root cause per `user-debugging`, then fixing one place in `<module>` | Treats the root cause, avoiding the same defect reappearing via another trigger path |
| Bad | Adding multiple special cases to swallow exceptions | The root cause is not located and the failure is masked |
| Boundary | A defect that cannot be reproduced: record the environment and input and mark it unreproduced | Preserve clues without committing a speculative fix |

## Boundary cases

- When a defect cannot be reproduced, mark "unreproduced" and the steps tried; **do not fabricate a root cause**.
- When rollback would discard uncommitted changes, back up first and obtain explicit consent from the user; do not roll back without consent.
