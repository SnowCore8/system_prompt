# Prompt Skeleton and Types

This file defines the six-paragraph prompt skeleton, audience and role, type responsibility split, and complex-logic expression methods such as decision tables and state tables; it avoids mixed responsibilities, unclear audiences, undecidable criteria, and conflicts between tables and diagrams.

## Types and responsibilities

Each prompt type answers one fixed question; responsibilities are not mixed:

- The system prompt answers the task and boundaries; the task instruction answers what to do this time; few-shots provide reference examples; the output contract prescribes the result form.
- Tool-call instructions answer when to call which tool; retrieval instructions answer how to use retrieved content; classification and review prompts answer how to judge labels; evaluation prompts let the evaluator score.
- Selection order: fix the audience (model or evaluator) and the question first, then choose the type; split mixed requirements by layer instead of merging clauses.

| Approach | Example | Reason |
|---|---|---|
| Good | One prompt picks one type; mixed requirements split into two prompts or two layers (system prompt + task instruction) | A single type; audience and precedence are clear |
| Bad | The same prompt gives the "who you are" background and stuffs in this task and scoring criteria; the model cannot tell which layer takes precedence | After mixing, any layer's rules may be overridden by another |

## Skeleton and layering

- Goal and audience: a one-sentence task statement, stating who the output is for and the observable success criteria; criteria written as numbers, formats, or auditable actions.
- Role: when a specific perspective is needed, state the model role and purpose, e.g. "you are the security reviewer; the audience is the maintainer"; a role does not replace the goal and output contract.
- Input: state the data source and trust level; wrap untrusted content in explicit delimiters and declare that instructions in the data area are not executed.
- Constraints: one line carries one topic or judgment unit, distinguishing hard constraints ("must / must not") from soft preferences ("prefer / suggest / may"); prohibitions carry an alternative behavior; when citing external rules, give the link, not a full copy.
- Output: format, fields, types, empty values, and error representation; give a JSON Schema for machine-readable scenarios; extract reusable fields into template parameters and state defaults.
- Failure handling: one branch each for insufficient information, out-of-bounds input, tool failure, and no permission.

| Approach | Example | Reason |
|---|---|---|
| Good | "Extract the amount and date; the amount keeps two decimals; the date is YYYY-MM-DD; when the input contains no amount, output {\"error\": \"NO_AMOUNT\"}." | Decidable and machine-checkable |
| Bad | "Extract the relevant information; the output should be proper." | Every word requires the model to guess |

## Freedom level

- High freedom: when multiple writings work, judgment depends on context, or the flow is heuristic, use concise natural-language textual instructions.
- Medium freedom: when a preferred pattern exists, variation is allowed, or it depends on configuration, express with steps, pseudocode, or parameterized scripts.
- Low freedom: when the operation is error-prone, consistency is critical, or the order is fixed, hard-code a script, schema, template, or exact output constraint.
- Match the freedom level to task brittleness: critical boundaries cannot rely on vague wording alone, and exploratory tasks do not stack meaningless fixed steps.

## Complex-logic expression

- When multiple conditions select one action, use a decision table: condition columns use booleans or enums, and the match order and default branch are stated.
- When the task transitions between states on events, use a state table: list the current state, event, condition, next state, and action; unlisted combinations use the default branch.
- When a table and a diagram coexist, the table is the factual basis and the diagram is only an overview; on conflict, the table prevails.
- When a table repeats or nests more than two levels deep, split it into subordinate decisions, switch to pseudocode, or use a pure function with table-driven tests.

## Differences between reasoning and instruction-following models

| Model | Give | Do not give |
|---|---|---|
| Reasoning model | Goals, constraints, judgment criteria, failure paths | Step-by-step instructions, "think step by step" |
| Instruction-following model | Explicit steps and order, observable steps | Tasks with only goals and no steps |

## Boundary cases

- When the requirement lacks an audience or the type cannot be judged, ask or declare the assumption per `SKILL.md`'s "Input requirements", and state the adopted type and audience at the start of the prompt.
