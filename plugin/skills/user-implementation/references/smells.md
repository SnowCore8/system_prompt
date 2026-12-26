# Smell Handling

This file defines smell thresholds, no-refactor cases, and the legacy-project exemption baseline, avoiding gut-feel extraction adding indirection layers, incidental scope expansion, or a one-shot large refactoring abandoned halfway. After completion, confirm every refactoring maps to a threshold or has an auditable escalation reason.

## Smells and thresholds

The following thresholds are all default trigger conditions; the project may override defaults in `<smell-config>`:

- Duplicate code: the same code block appears at two or more locations for more than `<duplicate-lines>` (default 6) lines, and changing one place must be synchronized with the rest.
- Long function: more than `<function-lines>` (default 60) lines, or carrying two or more unrelated responsibilities.
- Long parameter list: more than `<param-count>` (default 5) parameters, and two or more of them are always passed together.
- Data clumps: three or more (`<field-count>` default 3) fields always appearing together in two or more function signatures.
- Switch statements: judgments about the meaning of the same type scattered across two or more locations.
- Reaching any threshold triggers refactoring by default; when it falls under "no-refactor cases", record the reason per that section.
- Below threshold, refactoring may be warranted by readability, correctness, or boundary requirements, but must be recorded with auditable evidence such as review comments, complexity, or line length; **do not extract by gut feel, and do not extract for its own sake**.

## No-refactor cases

- Danger zones lacking tests where characterization tests cannot be added.
- Scope creep, i.e., incidental changes outside the current task.

## Legacy projects and switch replacement

- Pre-existing violations in a legacy project must be registered as an exemption baseline.
- When changing a file, only execute the new structure in that file; the exemption baseline must shrink with remediation until deleted; **a one-shot large refactoring is inevitably abandoned halfway**.
- Switch-statement replacement prefers polymorphism replacing type switches and table-driven replacing data switches, and tests must come first.

| Approach | Example | Reason |
|---|---|---|
| Good | The same validation branch duplicated 8 lines across 3 files, exceeding the `<duplicate-lines>` default; extract after attaching the files and line numbers of the three call sites | Threshold reached with auditable basis |
| Bad | A 55-line function below the 60-line default split into 3 layers of indirect calls because "it looks like a long function" | Below threshold with no escalation evidence; gut-feel extraction |
| Boundary | A 70-line function handling both authentication and pagination | Exceeds threshold and carries two unrelated responsibilities; refactoring triggered |

## Boundary cases

- When the project threshold configuration `<smell-config>` is undefined, adopt the default thresholds and note it in the delivery note; when the project configuration cannot be read, confirm with the user first; **do not assume looser thresholds on your own**.
- When it cannot be judged whether a change is incidental scope creep or required by the current task, treat it as scope creep first and ask the user; do not silently include it.
