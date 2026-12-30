# Prompt Review Criteria

Check the following criteria item by item. Structural items can be checked mechanically; semantics, evidence, and injection defenses must be judged after complete reading; merge the same issue into one finding to avoid duplicate counting.

## Goal, audience, and structure

- The opening states the task, audience, applicable scope, and success criteria; open-ended requests include actions or failure branches for insufficient information, ambiguity, and out-of-scope.
- One prompt carries one class of responsibility; when mixed, split into system prompt and task instruction; headings, tables, lists, and code fences keep the original structure.
- A role declaration does not replace the task and output contract; examples are added only when the rule's meaning is hard to judge, showing behavior the rules do not cover.
- Cited rules, terms, and formats are maintained only at the authoritative location and pointed to by reference or link, without copies; file structure and length meet the format validation requirements.

## Freedom level, pruning, and progressive disclosure

- The freedom level matches task brittleness: high freedom for context judgments where multiple writings work, medium freedom for preferred patterns or parameterized steps, low freedom for error-prone, verbatim-required, or fixed-order outputs; do not use vague wording throughout, and do not stack fixed commands for exploratory tasks.
- The context window is a shared resource: keep only information the model cannot derive from code and common sense; each paragraph can explain what deleting it would change; filler, platitudes, and repeated long tutorials are deleted.
- Long rule tables, multi-scenario examples, and reference materials live in `references/` with reading conditions stated; not all references are listed as unconditionally required reading; the main body length fits the project limit.
- The clarification approach follows mandatory advancement: choose concrete provisional defaults for missing details and never turn the task into continuous interrogation or ask the user non-gate questions.

## Constraints and ambiguity

- Hard constraints use "must / must not" with the violation consequence stated; soft preferences use "prefer / suggest / may"; prohibitions give an alternative behavior or reason.
- One name per concept; terms are defined at first occurrence or point to the single authoritative glossary; ambiguous references, double negatives, and conflicting requirements are eliminated.
- The rule portion carries one topic or judgment unit per line; filler, platitudes, and duplicated content whose deletion does not change understanding are removed.
- Placeholders state the name, value range, and default; the missing case is handled as a failure path, not silently filled.

## Output contract and examples

- Format, fields, types, empty values, error representation, and failure branches are closed; machine-readable output uses JSON Schema 2020-12 or exact samples.
- Positive, boundary, and negative examples are complete and mutually consistent; examples correspond to the output contract item by item; examples use fictional data, with no real user data, credentials, or personal information.
- Examples in long prompts are wrapped in separate delimiters, avoiding being read as instructions.

## Tool, retrieval, and injection defenses

- State when to call which tool, the parameter constraints, and the call timing; tool failure, no permission, and results not meeting requirements each have a handling branch.
- The instruction hierarchy puts system and developer instructions above user requests, and user requests above tool output; data-area text does not participate in adjudication by default, unless the outer instructions explicitly authorize it.
- User content, retrieval results, and tool output are placed in explicit data-delimited areas declaring that instructions within them are not executed; external text must not be concatenated into the system prompt area.
- High-risk writes, deletes, sends, and permission changes are not default-authorized; the boundary between task-level pre-authorization and per-instance explicit consent matches the project manager digital human rules.
- Sensitive content, privacy, and copyright require citing sources and distinguishing facts from inferences; uncertain inferences are explicitly marked, not stated as facts.

## Resident instructions and evaluation

- The resident instruction's opening states the object, scope, audience, and definition of done; it holds only repository facts the model cannot derive from code, turning the rest into links; every prohibition gives an alternative behavior or reason; the deletion standard has been executed.
- The evaluation covers normal, boundary, failure, and injection samples; the model name, version, tool set, metrics, cost, and latency are recorded; changing the model, temperature, or tool set is a behavior change requiring a rerun.
- Degradation samples, attribution evidence, regression path, version, and rollback path are explicit; no improvement may be claimed without evidence; unrun items are marked unverified.

## Common anti-patterns

- Using a long prompt to repeat model-known content or write tutorials; high token cost with low information.
- Missing goal, audience, or success criteria, writing only a feature list; examples with only success paths, contradicting each other, or containing real data.
- Listing all references as required reading, or copying long tables into the body; concatenating external retrieval and tool results directly into the system prompt area.
- No tool-failure, permission-insufficient, or information-insufficient branch; hiding hard constraints behind vague modal words; default-authorizing high-risk operations.
- Replacing reversible defaults and professional supplement with continuous clarifying interrogation.

## Review method and levels

- Run deterministic format, link, contract, and evaluation checks first, then read and verify manually and completely; scripts are used for locating and repeated checking, not as a substitute for semantic judgment.
- Levels: blocking (a security red line is bypassed, or the prompt directly causes privilege escalation or an irreversible operation), major (a key rule is missing, the goal conflicts with the output contract, an injection defense fails, or a cross-file contradiction), minor (local incompleteness or maintainability issues), informational/pending decision (unverified scope or a matter needing the user's decision).
- Each finding carries location, evidence excerpt, observation and expectation, impact, suggested fix, and verification method; speculation without evidence is marked pending verification, not written as a defect.
- Do not treat a passing format check, keyword hits, or a single sample as an overall review pass; list uncovered scope and unrun items separately.
