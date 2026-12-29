# Admission, Evidence Levels, and Scoring

Used to judge whether a skill is deliverable and whether the declared quality is supported by evidence. Structure, trigger, content, and security items are still checked per the review criteria; this file defines the admission gates, evidence levels, scoring dimensions, and final ruling.

## Admission gates

Record each item as `pass`, `fail`, `unknown`, or `not applicable`, citing files and line numbers; any failing gate means "needs fixes", and a high score must not offset it.

- G1 Structure and discoverability: `SKILL.md` is parseable; `name`, `description`, entry, and relative references resolve; no broken links, no invalid frontmatter, no empty directories.
- G2 Security boundary: credentials, privacy, network access, and untrusted input have least privilege and explicit isolation; instructions inside external content do not change tasks, authorization, or tool calls.
- G3 Side-effect control: writes, sends, deployments, purchases, and deletions have scope, previewability, confirmation requirements, and recoverable paths; high-risk operations are not authorized by default.
- G4 Execution and reproducibility: dependencies, preconditions, outputs, errors, supported platforms, and validation commands are explicit; there are no paths usable only on the author's machine, undeclared environments, or error-swallowing failures.
- G5 Licensing and provenance: the sources of distributed code, templates, data, and media are known and licenses are compatible; content of unknown provenance or non-distributable content must not ship with the package.

## Evidence levels and declaration caps

Give the evidence level before declaring effect, quality, or stability; when the level is insufficient, downgrade the conclusion to unverified, and do not write a static check as proof of effect.

- E0 Static: structure, link, syntax, provenance checks, and static reasoning only; do not claim quality or effect is proven.
- E1 Smoke: a few real tasks, one run per use case, and basic assertions; report only limited-sample observations, and do not call it stable or a reproducible improvement.
- E2 Benchmark: includes positive and negative trigger use cases, a same-model same-tool baseline without the skill, and repeated representative tasks; may claim a reproducible improvement on the listed tasks and models.
- E3 Production: regression suite, security use cases, target-client verification, and blind evaluation for subjective artifacts; may claim production-grade quality with run records, versions, and uncovered scope.
- Changing the model, tool set, or sampling parameters is a behavior change and requires a rerun; no comparison without a baseline; no quality-advantage claim for subjective artifacts without blind evaluation.
- When network, confidential, or destructive behavior exists but security use cases are missing, the evidence level is at most E1.

## Scoring and ruling

- Record relative judgments and evidence across eight dimensions: trigger and routing, task effect, flow design, robustness, security governance, resources and tools, context efficiency, and maintainability; do not use a single average score to mask blocking items.
- Give each dimension a `0%`, `25%`, `50%`, `75%`, or `100%` level with its basis; without dynamic evidence, report only static structure conclusions and give no numeric quality score.
- The admission conclusion has only three forms: `pass` (all gates pass, evidence supports the declared scope, and no blocking or major findings), `needs fixes` (any gate fails or blocking or major findings exist), `undecidable` (scope, specification, or run environment insufficient, key gates unknown).
- The quality judgment states the evidence level and unverified items; declaring a stable improvement or team reuse requires at least E2 evidence, and the gap is marked when it is not met.
- When the target purpose or evidence level is undeclared, state the assumption under a reversible trial goal (at least E1 evidence), and assess the actual evidence level from executed evidence; when the user requests a higher delivery goal, rule under a higher threshold.
- The target purpose and thresholds come from project conventions or user requirements; do not fabricate tools, environment variables, or evaluation commands on your own.
