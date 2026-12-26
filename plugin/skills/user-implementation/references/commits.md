# Small-Step Commits and Commit Splitting

This file defines the split granularity, test attachment, commit notes, and pre-commit self-check of small-step commits, avoiding one large commit masking behavior changes, or unrelated changes mixing with a fix so they cannot be rolled back separately. After completion, confirm each commit corresponds to one intent and is independently rollbackable.

## Splitting discipline

- One logical unit per commit; a logical unit means the complete change set for one intent, excluding unrelated changes, such as one defect, one refactoring, or one feature point.
- The commit note must state "why the change" in one sentence; if it cannot, the split granularity is not met.
- Commit immediately after a logical unit is complete and passes relevant verification, without waiting for the user's request; except when the user explicitly requests not committing or repository rules forbid it.
- Behavior-change commits must carry the corresponding tests; refactor commits keep existing tests unchanged and run the relevant tests.
- During development, only run the cases relevant to the change; only run the full test `<test-command>` (when unconfigured, use the project's existing test entry; when it cannot be confirmed, mark it unrun) for cross-module, shared configuration, dependency, or build-system changes, or before delivery when the overall state must be confirmed, and state the run scope in the delivery note.
- Fix-versus-refactor judgment is in `references/refactor-vs-fix.md`.
- Functional defects found during task execution that affect the goal may be committed in the same batch as this task, with the defect, fix, and verification stated in the commit note.
- Incidental refactoring, formatting, and unrelated issues must be recorded in the delivery note, not smuggled into the current commit, and must not interrupt the current task.
- A refactor commit contains only behavior-preserving transformations; **no behavior change may appear in the diff**.
- Every transformation in a refactor commit must be able to state its equivalence basis and inverse technique or rollback method.
- After every step, run the tests relevant to the change and keep the relevant suite passing; **do not make one large change and fix it afterward**.
- Every step must be able to independently explain "how the structure changed and why behavior did not"; the full suite follows the Global Agent Behavior Constraints' "verification by scope".

## Commit notes and self-check

- The commit note must state the reason and impact of the change, not activity descriptions like "changed a few files"; the title format is adjudicated by `user-naming`.
- Before committing, check debug residue, generated artifacts, secrets, and unrelated formatting; local configuration and temporary files **must not enter the commit**.
- When a pushed commit has problems, fix it with a new commit without per-instance explicit consent; after consent, execute as the user requests.

| Approach | Example | Reason |
|---|---|---|
| Good | `fix(rates): return RATE_MISSING when currency is missing` as a separate commit | States why in one sentence and the scope is auditable |
| Bad | Renaming three files incidentally while fixing a currency defect | One commit carries multiple intents; the defect part cannot be rolled back separately |
| Boundary | The same fix changes behavior and batch-renames internal helper functions | Renaming preserves behavior equivalence; it must be split into a fix commit and a refactor commit, not merged because it serves the same fix intent |

## Boundary cases

- When it cannot be judged which logical units a change contains, split by minimal rollbackable intent and mark the assumption; when still unjudgable, confirm with the user.
- When repository commit rules conflict with the immediate-commit requirement, follow the repository rules first and record the conflict in the delivery note.
