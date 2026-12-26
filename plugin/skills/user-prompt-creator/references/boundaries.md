# Resident Instruction File Effectiveness and Division of Labor

This file delineates the effectiveness boundaries and splitting method between the resident instruction file and project documentation, skills, runtime prompts, and tool contracts, avoiding rule duplication, hierarchy conflicts, and resident-text bloat. After completion, confirm every rule is maintained in one authoritative location only and the resident text is kept per the deletion standard.

## Effectiveness boundary

- The resident instruction file loads in every session and takes effect immediately; therefore every line is kept per the "does it prevent a specific error" standard.
- The order of precedence follows the Global Agent Behavior Constraints; the instruction file must not relax a higher level, and on conflict implement per the higher level and record the deviation.
- Project files provide only facts (build commands, directory structure, default style), not exemptions; on conflict with the Global Agent Behavior Constraints, the Global Agent Behavior Constraints prevail and it is recorded.
- When two mandatory rules at the same level cannot be satisfied simultaneously, follow the Global Agent Behavior Constraints and choose the lower-risk or stricter one to implement, recording the conflict in the delivery; report for the user's ruling only when the choice would change the object or cause an irreversible consequence; when an interpretation satisfying both exists, proceed by default autonomously and do not stop for a potential conflict.

## Division of labor and splitting

- Division with project documentation: the instruction part follows this skill, and the explanatory part follows `user-documentation`.
- Division with skills: on-demand loaded domain rules go into skills; the instruction file holds only the always-in-effect entries and exceptions, and does not copy skill text.
- Division with runtime prompts: one-off task prompts are written per this skill's "goal, audience, and structure" and "output contract and structured output"; for delivery response writing see `references/output-contract.md`, and the instruction file points to it by reference, not copying the text.
- Division with tool contracts: tool naming, schema, and error semantics are maintained in `user-mcp-engineering`; the instruction file only writes "when to use which confirmed tool".
- Splitting order: first turn long documents into links, then move details used by only some tasks into skills, and finally compress the resident text per the deletion standard.
- Project paths, commands, and thresholds are written as placeholders or project configuration references; content that cannot be shared across projects does not enter the resident text.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | AGENTS writes "test command: `<test-command>`; for architecture conventions see `docs/architecture.md`" | Holds only resident facts and links details; the reader can locate them |
| Bad | Copying `user-api-data`'s error-envelope rules wholesale into AGENTS | Rules maintained in duplicate inevitably drift after the skill updates |

## Boundary cases

- When project-fact ownership is unclear, check the existing documentation and configuration first; when still uncertain, mark the assumption and handle per the higher level of effectiveness; do not copy rules.
