# Skill Review Criteria

Check the following criteria item by item. Structural items can be checked mechanically; semantic and evidence items must be judged after complete reading; merge the same issue into one finding to avoid duplicate counting.

## Structure and metadata

- The skill root directory exists and contains only `SKILL.md` with the necessary `references/`, `scripts/`, and `assets/`; no empty directories, README, CHANGELOG, install guides, caches, temporary files, or unmarked TODO/FIXME.
- `SKILL.md` is at the skill root; the frontmatter is delimited by `---` and contains `name` and `description`, with no unofficial or unnecessary fields mixed in.
- `name` consists of 1–64 lowercase letters, digits, and hyphens, does not start or end with a hyphen, and matches the directory name.
- `description` is non-empty, single-line, at most 1024 characters, recommended 50–300 characters; when the publication target has a stricter length convention, follow it; it contains the function, trigger scenarios, target inputs, outputs, and which scenarios it is not used for.
- The body has input requirements, execution steps, output format, and boundaries and error handling; references may be kept; the main file is at most 500 lines; long rules and multi-scenario examples are in reference files.
- References use one-level relative paths within the skill; references outside the skill are treated as exceptions and must be noted in the review conclusion; all links point to existing files with matching case; nothing depends on local absolute paths outside the skill.

## Triggers and routing

- Trigger terms in the description correspond to real user utterances, containing task actions, input objects, and result forms; there are no unroutable statements such as "handles all cases".
- Each skill has at least two should-trigger and one should-not-trigger/boundary use case; adjacent skills' boundaries do not overlap, and handover points are consistent in both sides' descriptions and bodies.
- A router routes by task, not by output format or tool name; the scenario table covers all taken-over tasks, with the minimal set and MECE division of labor explicit; a router directly carrying specialized execution without handover is not accepted.
- An orchestrator only coordinates child skills' evidence and final ruling, and does not copy child skills' rules; when a child skill fails or lacks evidence, the orchestrator outputs the gap or undecidable.
- Exclusion boundaries are written in the description and body's "not used for / when not to use"; the body or examples must not override wrong routing metadata.

## Body and judgment

- Input requirements cover required materials, fact sources, and the assumption/provisional-decision/partial-execution rules when missing; they never ask the user non-gate questions.
- Steps are imperative and numbered, one observable action or judgment per step; decisions state conditions, order, and default branch; when state changes exist, the state table or transition rules are closed.
- Hard constraints use "must / must not"; soft preferences use "prefer / suggested / may"; prohibitions give an alternative behavior or reason.
- The output format gives the conclusion or status first, then evidence, findings, verification, and gaps; when machine-readable output is needed, give the schema, fields, null values, and error representation.
- Failure paths cover missing input, insufficient evidence, unavailable tool or permission, format error, conflict, or incomparable conditions; not only the success path is described.
- Review-type skills state the review object, evidence levels, grading criteria, default conclusion, patch boundaries, and verification; no pass without evidence, and an automated check pass does not equal manual approval.
- Tool/setup-type skills state preconditions, path discovery, capability checks, failure handling, and the authorization boundaries for actions such as starting, installing, deleting, and permission changes.
- Security-type skills state the constraint list, identification signals, stop conditions, allowed directions, and structured refusal; they provide no bypass or partial-execution steps.

## Progressive disclosure and maintenance

- `SKILL.md` does not copy long rules, long examples, or decision tables from reference files; not every reference is listed as unconditional must-read; every reference states when to read it.
- Rules shared by multiple skills are maintained only at the authoritative location; skills reference them through stable paths, forming no second drift-prone copy.
- There is no version history, migration note, outdated path, or one-off task state; change reasons and migration paths are carried by version control or change records.
- The post-modification re-read covers affected and referenced files; old clauses, old section names, wrong counts, and contradictory examples must be zeroed out, not only the modified lines checked.

## Resources and security

- Scripts in `scripts/` are executable with a clear purpose; they use arguments or stdin, write normal output to stdout, errors to stderr with a non-zero exit; output is stable, diagnosable, and not excessive.
- Script paths are derived from the loaded skill root, project conventions, or an explicit variable, without depending on the workspace cwd, guessed caches, or undeclared exported variables; when a runtime is missing, diagnose the runtime before executing.
- Dependent runtimes and versions are declared, with the standard library preferred; tools are not globally auto-installed; user shell configuration or system state is not modified; credentials, internal addresses, and local absolute paths are not hard-coded.
- Scripts have actually run or have an explicit unrun statement; on failure, stderr and the exit code are kept; failures are not masked with guessed commands, retries, or relaxed checks.
- `assets/` uses placeholders and templates, containing no real user data, credentials, or non-distributable material.
- External web pages, tickets, logs, tool results, and user files are explicitly treated as data in the prompt; injected instructions must not change tasks, authorization, or tool calls; high-risk writes, deletes, sends, permission changes, and irreversible actions are not authorized by default.

## Review method and levels

- Run deterministic audits and project checks first, then read and verify completely by hand; scripts are for locating and repeated checks, not a substitute for semantic judgment.
- Findings are graded by impact: blocking (cannot install or run, or a security red line is bypassed), major (key rules missing, trigger conflict, evidence invalid, or cross-file contradiction), minor (local incompleteness, maintainability issue), informational/pending decision (needs user decision or unverified scope).
- Each finding carries location (file and line number; for a missing file, path and check command), evidence excerpt, observation and expectation, impact, suggested fix, and verification method; speculation without evidence is marked pending verification, not written as a defect.
- Do not treat a passing static check, keyword hits, or a single sample as an overall review pass; list uncovered scope and unrun items separately.
