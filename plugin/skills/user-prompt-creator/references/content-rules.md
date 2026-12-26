# Resident Instruction File Content Rules

This file defines the content standard, prohibition writing, constraint grading, tone, audience, and the context retention and deletion standard, avoiding resident text filled with undecidable requirements, absolute wording, and redundant content the model can derive on its own. After completion, confirm every resident entry can answer the specific error it prevents and gives an observable judgment.

## Content standard

- The three opening elements: object, audience/applicable role, and scope with the definition of done; the definition of done states clearly "what state constitutes completion", giving acceptance a verifiable basis.
- Every rule gives observable judgment conditions: thresholds, commands, fields, or auditable actions; do not use "reasonable" or "appropriate" as criteria.
- The context window is a shared resource: write only information the model cannot derive from code and common sense; before adding a paragraph, confirm that deleting it would change behavior or understanding; do not write generic requirements the model already knows.
- Ask at most one or two key questions at a time, prefer proposing a concrete default for the user to correct, and do not interrogate continuously; continue directly when inferable from repository facts.
- Define terms at first occurrence or point to the unified glossary; use one name per concept throughout.
- Eliminate ambiguous pronouns, double negatives, and mutually conflicting clauses; maintain one requirement in one authoritative location only.

## Prohibitions and emphasis

- Prohibition writing: give the alternative behavior first; when an alternative is infeasible, give the reason; red lines (prohibitions involving confidentiality, authorization, irreversibility, and honesty) may give only the reason.
- Constraint grading: hard constraints use "must / must not", soft preferences use "prefer / suggest / may"; do not use the same modal word for both.
- Tone grading: ordinary requirements use plain imperative; red lines use whole-sentence emphasis; absolute wording such as "never" is reserved for red lines.
- Priority declaration: "earlier rules take precedence" is written in a prominent position; numbers do not carry priority.
- Conflict handling: when two rules conflict unconditionally, delete one, or add the applicable condition.

## Context and hierarchy

- The context holds only information the model cannot derive from code: build commands, how to run tests, repository conventions, required architecture decisions, and environment variables.
- Long documents become links, not pasted text; one line carries one topic or judgment unit; do not compress multiple topics into one paragraph.
- Write after verifying: before writing into the file, verify tools, commands, and configuration keys in the repository or configuration; write only what can be verified, ask first when it cannot, do not write before confirmation, and delete directly what is determined unneeded.
- When declaring the instruction hierarchy, align with the host rules' order of precedence; for data-area and instruction-hierarchy writing see `references/tool-instructions.md`.
- An instruction file for open-ended requests gives one action each for insufficient information, ambiguity, and out-of-scope requests; it includes at least a "cannot handle" branch.
- This file writes only the task's own content rules and does not carry the project choice of adjusting tone and detail per target model.

## Context retention and deletion standard

| Include | Exclude |
|---|---|
| Shell commands the model cannot guess | Content obtainable by reading code |
| Style requirements differing from language defaults | Generic language conventions |
| How to run tests and the runner | Detailed API documentation (make it a link) |
| Repository conventions (branches, commit format) | Fast-changing information |
| Project-specific architecture decisions | Long explanations or tutorials |
| Required environment variables | Self-evident requirements |

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | "Commit messages use `type(scope): summary`; the reason goes in the body; see `<test-command>` for the test command." | The requirement is executable and verifiable |
| Bad | "Code should be clear, commits should be proper, and write tests as much as possible." | No judgment condition; the model can only guess |

## Boundary cases

- When the project fact a rule corresponds to cannot be verified, mark the assumption or ask first; do not write into the resident text before confirmation.
