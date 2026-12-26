# Prompt and Resident Instruction File Validation

This file defines the machine-checkable items, manual semantic verification, and conclusion recording method for resident instruction files and prompts, avoiding format passing masking undecidable rules, leftover placeholders, or rule conflicts. After completion, confirm the machine checks exit 0 and manual verification gives a decidable conclusion item by item.

## Machine checks

Machine checks cover auto-decidable items; exit code 0 means pass:

- No trailing whitespace at line ends; the file does not use tabs.
- Code fences are paired; heading levels do not skip; the file ends with a single newline.
- Relative links point to existing files; link anchors resolve.
- When the project has CI, the check command runs in CI in strict mode with warnings treated as failures and eliminated at the source; without CI, run the same check before commit.

Machine checks judge format only, not semantics: whether rules are decidable, whether prohibitions give alternatives, and whether examples cover boundaries must all be judged manually item by item; do not let format passing mask content problems.

## Manual verification

- Go through it line by line per the deletion standard: for any line that cannot state which specific error it prevents, delete it.
- Move details used by only some tasks into the corresponding skill or documentation, keeping a summary and loading guidance in the body.
- Check unconfirmed items: verify per `user-prompt-creator`'s `references/content-rules.md` write-after-verifying requirement; send back for supplementation when unverified items are found.
- Check placeholders and to-be-filled items: do not keep unmarked TODOs or false values; not-ready markers such as TODO and FIXME left when conditions are insufficient must state the location, reason, impact, and resolution condition and be explicitly disclosed, then actively resolved, completed, and verified once the conditions are met.
- Check whether two rules conflict: trigger conditions, exceptions, and failure paths must be closed, and every rule decidable.
- Check audience and examples: every specification has a clear reader; when trigger conditions, exclusion boundaries, and failure paths admit multiple interpretations, give a positive or negative example, with fictional example data.
- Check uncertainty and constraint grading: there is a clear action when information is insufficient, and hard constraints and soft preferences are distinguished with different modal words.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | Format check exit 0; manual verification keeps the line after noting "deleting this line would miss the pinned-version requirement" | Machine and manual conclusions are recorded separately |
| Bad | Declaring rules unambiguous just because the format check passes | Format passing does not prove semantic decidability |

## Boundary cases

- Semantic items the machine checks cannot decide must be verified manually; those that cannot be verified are marked unverified with the supplementation method, not covered by format passing.
