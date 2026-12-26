# Content Map

Responsibility boundaries and resource index for the 17 skills. This table is maintained manually; the source of truth for rules and skills is in `plugin/`; [AGENTS.md](../AGENTS.md) serves only as the agent project instructions. `tests/skill/test_derived_indexes.py` checks that this table and the prompt inventory list every skill name.

## Content layers

| Layer | Content | Carrier |
|---|---|---|
| Global agent behavior constraints | The five invariant groups of confidentiality, authorization, irreversibility, honesty, and intent, plus expression and interaction rules and general coding constraints | The rules file in `plugin/` |
| Coding constraints layer | Rules for code, interfaces, data, tests, build artifacts, and documentation, plus skill engineering rules | The skill directories in `plugin/` |
| Engineering tools layer | Hooks, assembly, packaging, validation, and release | `plugin/`, `scripts/`, `.github/` |

## The 17 skills

| skill | Responsibility scope |
|---|---|
| `user-api-data` | API contracts, resources and errors, pagination and idempotency, authorization boundaries, schema migration, data retention |
| `user-architecture-design` | Module boundaries, layering and dependencies, data flow, framework choice, testable seams, ADR decision records |
| `user-code-style` | File layout, formatting, dependencies, configuration, errors and logging |
| `user-comments` | Inline comments, doc comments, file headers, markers, deprecation, legal headers, tool directives, commented-out code |
| `user-concurrency` | Shared state, synchronization primitives, deadlocks, async and concurrency models, concurrency testing, immutability, message passing |
| `user-debugging` | Defect reports, reproduction, bisection, root cause analysis, complete fixes, regression verification |
| `user-documentation` | README, design docs, tutorials, guides, runbooks, change records, doc sites, ADR page organization, sync checks |
| `user-implementation` | Small-step commits, keeping increments runnable, refactor judgment, cross-platform porting, safe techniques, code smell handling, completion checks |
| `user-mcp-engineering` | Transports, tool naming and description, parameter schema, error semantics, registration security, contract tests, versions |
| `user-naming` | Naming for files, directories, packages, types, functions, variables, APIs, databases, configuration, tests, commits, branches, tags, and assets |
| `user-performance` | Performance goals, benchmarking and profiling, common bottlenecks, optimization discipline, cache and index trade-offs, complexity analysis |
| `user-project-structure` | Directory and package boundaries, import graphs, public entries, generated and third-party directories, structure checks |
| `user-prompt-creator` | Prompt structure, output contracts, examples, tool and retrieval instructions, injection defenses, resident instructions, evaluation and versions |
| `user-prompt-review` | Prompt review, constraint and output contract checks, injection defenses, resident instruction validation, evaluation evidence and regression |
| `user-skill-creator` | Skill selection, trigger boundaries, progressive disclosure, references/scripts/assets, and validation |
| `user-skill-review` | Skill structure, triggers, evidence, admission gates, evidence levels, script security, and cross-skill conflict review |
| `user-testing-quality` | Test layers, quality thresholds, coverage, static analysis, environment alignment, flaky test handling |

Each skill's `SKILL.md` gives input requirements, execution steps, output format, and boundary handling; detailed material and resources live in each skill's `references/`, `scripts/`, and `assets/`; see [prompt-inventory.md](prompt-inventory.md) for the prompt inventory. When adding or renaming a skill, update this table and run the relevant validation for the change scope; run `scripts/check.sh` for cross-module changes or when confirming overall state before delivery.
