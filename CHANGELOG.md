# Changelog

Organized per [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/); version numbers follow [SemVer 2.0.0](https://semver.org/spec/v2.0.0.html).

## [14.0.0] - 2026-12-30

### 变更（14.0.0）

- 插件包整体重写为中文数字人 **digital-human**：包名、Qoder 插件名、DSH 与 Qoder npm 包名、规则文件、工作区状态目录、DSH 提供者标识与发布产物名全部改为数字人命名；规则、技能、提示词、插件描述与仓库文档正文统一使用中文。
- 数字人规则重写为 `plugin/rules/digital-human.md`：用户请求即完整授权与唯一使命，绝不向用户提问、请求确认、等待指令或请求批准；缺失信息自行查证与假设，方案自行决定并立即执行；取消全部硬审批边界、决策包、等待清单与审批门禁；保留强制推进、目标驱动推进、自主推进循环、持久化工作区状态、证据与完整交付要求。
- 17 个项目管理技能替换为 17 个数字人执行技能（`dh-requirement-execution`、`dh-task-planning`、`dh-research`、`dh-code-engineering`、`dh-debugging`、`dh-data-analysis`、`dh-document-authoring`、`dh-automation`、`dh-decision-making`、`dh-problem-solving`、`dh-quality-review`、`dh-verification`、`dh-workspace-state`、`dh-goal-advancement`、`dh-tool-orchestration`、`dh-communication`、`dh-delivery-handoff`）；4 个技能与提示词工程技能（`user-skill-creator`、`user-skill-review`、`user-prompt-creator`、`user-prompt-review`）同步重写为中文并去除旧审批提法；`pm-cost-estimation` 的 EVM 脚本与对应测试删除。
- `project-health-review` 命令替换为 `execute-requirement`，直接执行用户需求并交付成品与证据；两端钩子提醒改为中文数字人契约，Qoder 与 DSH 保持逐字一致。
- 校验脚本、打包脚本、本地安装脚本、工作流、测试与维护文档同步新命名与中文契约；本地安装脚本在安装 digital-human 时移除旧包 `project-manager-digital-human` 的安装与缓存。

### 迁移与回滚（14.0.0）

- 迁移：Qoder 插件名由 `project-manager-digital-human` 改为 `digital-human`，npm 包改为 `@snowcore8/digital-human-qoder` 与 `@snowcore8/digital-human-dsh`；工作区状态目录由 `.project-manager-digital-human/` 改为 `.digital-human/`；命令由 `/project-health-review` 改为 `/execute-requirement`；旧 `pm-*` 技能目录与 `/project-health-review` 不再提供。升级后卸载旧插件并安装新包，删除旧状态目录或将其内容迁移到 `.digital-human/`，并将 `.digital-human/` 加入受管项目的 `.gitignore`。
- 回滚：回退到 13.2.0 并重新安装 `project-manager-digital-human` 对应包；已发布版本不复用版本号，修复通过新版本发布。
- 已知问题：无。

## [13.2.0] - 2026-12-30

### Changed (13.2.0)

- Mandatory advancement is now the always-on project manager default in the rules, all 21 skills, the `project-health-review` command, and the Qoder and DSH reminders: the digital human never asks the user non-gate project questions or pauses reversible work for confirmation, makes explicit assumptions and recorded provisional decisions, executes the next unblocked step immediately, and treats non-gate questioning or confirmation pausing as a task failure.
- The rules define non-gate questions, require an assumption/provisional-decision/execution path for missing information, remove open questions and confirmation requests before sending, limit user requests to one consolidated approval block of at most three prefilled hard-gate decision packets, and add protected-file or credential access to the hard approval boundaries.
- Goal-driven advancement: a direct multi-step project request creates or continues a bounded Goal on that turn when host Goal tools are available without asking permission, and Goal rounds follow the mandatory advancement default with hard-approval hold rules.
- Qoder and DSH reminder text, plugin descriptions, locale, display docs, READMEs, glossary, content map, and repository instructions were synchronized; the new `tests/skill/test_mandatory_advancement.py` verifies the prohibition, all 21 skills, the command, and reminder parity, and the hook and DSH reminder assertions were updated.

### Migration and Rollback (13.2.0)

- Migration: no changes to package names, skill names, hook events, command name, or workspace layout; upgrade to 13.2.0 to enforce mandatory advancement in new sessions. Hard approval boundaries remain unchanged, so legal or regulatory advice, contract signature or binding external commitments, budget or payment approval, baseline or scope changes, material risk acceptance, deliverable sign-off, project or phase closure, external communications or publication, production project system writes, and protected-file or credential access still require explicit authorized approval.
- Rollback: revert to 13.1.0 and reinstall the corresponding package; published versions do not reuse version numbers, and fixes are released as new versions.
- Known issues: none.

## [13.1.0] - 2026-12-30

### Added (13.1.0)

- The project manager digital human can use host Goal tools or `/goal` for sustained project advancement: when a direct user request calls for ongoing progress, it creates a bounded session goal with verifiable completion evidence, approval stop conditions, round-limit and user-resume rules, and waiting-on tracking; the shared Qoder and DSH reminder and the health-review command now reference Goal-driven advancement, and each active Goal or explicit advancement request runs a state-first autonomous cycle that reads workspace state, selects the next unblocked step, executes it, and updates the registers.
- Persistent project workspace state now lives in `.project-manager-digital-human/` at the active workspace root and is excluded from Git; the folder keeps the project profile, baseline summary, status, actions, RAID register, decisions, waiting-on list, Goal state, and working artifacts linked to authoritative project records, and `pm-planning-integration` includes the workspace-state reference.

### Fixed (13.1.0)

- Local installation cleanup now ignores plugin data logs when checking for old-version references, so switching to 13.1.0 removes the previous cache on both Qoder CLIs even when memory plugin transcripts mention old cache paths.

### Migration and Rollback (13.1.0)

- Migration: no breaking changes to package names, existing skills, hooks, or configuration; upgrade to 13.1.0 to enable Goal-driven advancement and persistent workspace state, and add `.project-manager-digital-human/` to each managed project's `.gitignore` if it is not already present.
- Rollback: revert to 13.0.1 and reinstall the corresponding package; published versions do not reuse version numbers, and fixes are released as new versions.
- Known issues: none.

## [13.0.1] - 2026-12-30

### Fixed (13.0.1)

- The DSH plugin Overview tab now shows a user-facing Markdown overview in `docs/DETAIL.md` together with the feature preview illustration instead of an image-only page; `locale/en.json` keeps a concise hero description, and validation and tests require a text overview in the detail document.

### Migration and Rollback (13.0.1)

- Migration: no changes to package names, rules, skills, hooks, or configuration; upgrade to 13.0.1 to receive the corrected DSH overview.
- Rollback: revert to 13.0.0 and reinstall the corresponding package; published versions do not reuse version numbers, and fixes are released as new patch versions.
- Known issues: none.

## [13.0.0] - 2026-12-30

### Changed (13.0.0)

- The plugin package was fully transformed from coding and agent engineering constraints into **Project Manager Digital Human**: the rules file now defines the project manager mandate, order of precedence, confidentiality and privacy, authorization and decision rights, proactive progress and decision compression, irreversible commitments and change control, honesty, evidence, and status reporting, intent and scope handling, communication and interaction, project management constraints, and the 21-skill index.
- The 13 coding and agent-engineering `user-*` skills were replaced with 17 `pm-*` project management skills aligned with PMBOK 7, PRINCE2 7, ISO 21500, the Agile Practice Guide, earned value management, RAID, RACI, WBS, CAPA, benefits realization, and stage-gate practice; the four skill and prompt engineering skills `user-skill-creator`, `user-skill-review`, `user-prompt-creator`, and `user-prompt-review` are retained, bringing the suite to 21 skills. Each skill has focused references, and `pm-cost-estimation` ships a deterministic earned-value helper at `scripts/evm.mjs`; all 21 skills follow the Qoder Skill Specification and Agent Skills authoring conventions with concise descriptions, four-section bodies, progressive references, and declared script runtimes.
- The `/constraints-check` command was replaced with `/project-health-review`, which reviews artifacts and status against baselines, risks, governance, and evidence and outputs a RAG verdict, prioritized findings, a minimal decision queue of prefilled decision packets, and next actions without modifying plans or approving changes; the hook script became `inject-persona.js`, the DSH provider module became `persona.js` exporting `personaSection`, and the shared reminder now refers to the project manager digital human rules.
- The project manager digital human now defaults to proactive progress within project scope: reversible internal work proceeds under recorded provisional decisions, reversible missing inputs are handled with explicit assumptions instead of stalling, status reports and health reviews end with next actions and at most three prefilled decision packets, and waiting-on items are tracked; hard approval boundaries remain unchanged and the Qoder and DSH reminders were updated in sync.
- Package identities, version 13.0.0, and rules file were renamed in sync: Qoder plugin `project-manager-digital-human` (display `Project Manager Digital Human`), DSH package `@snowcore8/project-manager-digital-human-dsh`, Qoder npm package `@snowcore8/project-manager-digital-human-qoder`, repository package `project-manager-digital-human-repo`, artifact prefix `project-manager-digital-human-<package>-<version>.zip`, and rules file `project-manager-digital-human.md`; manifests, hook events wiring, locale, display assets, READMEs, validation and release scripts, workflows, documentation, and tests were updated together.

### Breaking Changes and Migration (13.0.0)

- Package names, plugin ids, DSH section and reminder ids, rules file name, command invocation, hook script names, and the 13 coding and agent-engineering `user-*` skill names changed; the old `global-agent-behavior-constraints` packages and the 13 coding and agent-engineering skills are removed, not kept as a parallel track, while the four skill and prompt engineering skills `user-skill-creator`, `user-skill-review`, `user-prompt-creator`, and `user-prompt-review` remain available. Install commands, npm URLs, zip links, `.qoder/rules/` file names, `/constraints-check`, `inject-constraints.js`, DSH configuration ids, and prompts or automations that reference removed `user-*` skills must migrate. Downstream workflows that still need the 12.x coding constraints must stay on 12.2.0 instead of mixing the two packages.
- Migration: remove the old Qoder plugin or DSH bundle and install `project-manager-digital-human` (Qoder) or `@snowcore8/project-manager-digital-human-dsh` (DSH); update local project rules from `global-agent-behavior-constraints.md` to `project-manager-digital-human.md` if the always-on rule was copied, replace `/constraints-check` with `/project-health-review`, and update skill references and configuration ids to the new names.
- Rollback: revert to 12.2.0 and reinstall the corresponding package; published versions do not reuse version numbers, and fixes are released as new versions.
- Known issues: none.

## [12.2.0] - 2026-12-28

### Changed (12.2.0)

- The global agent behavior constraints no longer list context budget exhaustion as a reason to stop with unfinished work; stopping before in-scope work completes remains limited to matters requiring user decision and observable platform limitations such as forced tool timeouts. The Qoder hook reminders, the DSH reminder, and the project instructions use the same wording.

### Migration and Rollback (12.2.0)

- Migration: no changes to package names, paths, hook events, or skill counts; reinstall or upgrade to 12.2.0 to receive the updated rules and reminders, and sync downstream prompts that referenced context budget exhaustion as a stop condition.
- Rollback: revert to 12.1.2 and reinstall the corresponding version; published versions do not reuse version numbers, and fixes are released as new patch versions.
- Known issues: none.

## [12.1.2] - 2026-12-27

### Fixed (12.1.2)

- The release workflow's breaking-change detection now keys on the dedicated `### Breaking Changes` section heading instead of a substring match on the changelog body, so a release whose prose merely mentions "breaking changes" no longer receives the false-positive header.

### Migration and Rollback (12.1.2)

- Migration: no changes to package names, paths, hook events, skill counts, or the installed plugin content; the fix affects the release workflow only.
- Rollback: revert to 12.1.1 and reinstall the corresponding version; published versions do not reuse version numbers, and fixes are released as new patch versions.
- Known issues: none.

## [12.1.1] - 2026-12-26

### Fixed (12.1.1)

- The release workflow no longer marks a non-breaking release as containing breaking changes: the breaking-change header is added only when the release body describes breaking changes instead of stating that there are none, so the always-present "Breaking Changes and Migration" heading no longer triggers it on its own.
- `scripts/check.sh` now parses the Python embedded in the `<<'PY'` heredocs of the shell scripts, so an embedded-Python syntax error fails local validation instead of surfacing only in the release workflow.

### Migration and Rollback (12.1.1)

- Migration: no changes to package names, paths, hook events, skill counts, or the installed plugin content; both fixes affect the release workflow and the validation script only.
- Rollback: revert to 12.1.0 and reinstall the corresponding version; published versions do not reuse version numbers, and fixes are released as new patch versions.
- Known issues: none.

## [12.1.0] - 2026-12-26

### Changed (12.1.0)

- The normative text now exists in one English copy: the global agent behavior constraints, the 17 skills, the hooks reminders, the `constraints-check` command body, the Qoder and DSH plugin manifests, and the READMEs were translated from Chinese to English with the established terminology; constraint semantics, rule determinations, and the order of precedence are unchanged.
- Removed the self-referential preambles that only re-listed each document's own section structure from the rules file, the skill references, and the root and docs Markdown; substantive scope, order-of-precedence, and cross-reference statements are kept as direct statements.
- Removed the Chinese localization: `plugin/locale/zh.json`, `plugin/docs/DETAIL.zh.md`, and the Qoder manifest's `descriptionZh` field are removed, so the DSH bundle and Qoder plugin display English only; the CJK alternatives in `audit-skill.mjs` and the legacy-heading checks in the tests stay on purpose to recognize legacy Chinese headings.
- The validation scripts, tests, and docs no longer require the removed localization files; the CHANGELOG format links point to the English Keep a Changelog and SemVer specifications.

### Breaking Changes and Migration (12.1.0)

- No breaking changes to the rule semantics, skill invocation names, hook events, package names, or zip layout. The user-visible change is the display language: the packages are English-only now, so users who relied on the Chinese locale see English text; the constraint content is semantically identical.
- Rollback: revert to 12.0.0 and reinstall the corresponding version; published versions do not reuse version numbers, and fixes are released as new patch versions.
- Known issues: none.

## [12.0.0] - 2026-12-25

### Changed (12.0.0)

- All skills renamed with the `user-` prefix: `prompt-engineering` split into `user-prompt-creator` and `user-prompt-review`, `skill-authoring` and `skill-review` renamed to `user-skill-creator` and `user-skill-review`, the remaining skills also gained the `user-` prefix, and the total skill count grew from 16 to 17; the rules index, prompt inventory, content map, README, manifests, and tests were updated in sync.
- `user-skill-review` added the G1–G5 admission gates, E0–E3 evidence levels, eight-dimension scoring, and admission verdict; the output template requires per-gate conclusions and evidence levels.
- The Qoder plugin manifest added `descriptionZh`, `category`, `tags`, and `logo`, with a new in-package `assets/logo.svg`; the README added install and uninstall commands; assembly, packaging, validation, and tests support `assets/` and display metadata in sync.
- Repo-wide fixes for issues found in the full read: unified rule wording for debug residue, commit splitting, ratio naming, 429 retries, MCP examples, document precedence, naming examples, deadlocks, and generated directories; fixed example table headers, description length criteria, and several wording typos; completed the license scope and user-level `AGENTS.md` deduplication notes.
- Fixed `scripts/check.sh` sensitive-file regex and wording, the 17-skill source assertion in `scripts/assemble.sh`, the version prompt in `scripts/dist.sh`, mdcheck's missed nested same-name tag reports, and `audit-skill.mjs` line counting; strengthened the index tests, fuzz silent assertions, time zone assertions, and test collection.
- The release manual, threat model, hook and injection documentation, security scope, and tests were updated in sync.

### Breaking Changes and Migration (12.0.0)

- Skill invocation names and directories all changed to `user-*`, and existing skills were split or renamed; `/skill-name` invocations, prompts, indexes, and automations depending on the old names must be updated to the new names. The plugin package name, zip layout, hook events, and the `constraints-check` command invocation name are unchanged.
- The Qoder plugin manifest added display fields; the current `qoderclicn plugins validate` emits harmless warnings consistent with the official CN package; skill bodies and constraint semantics have corrections, and downstream prompts depending on the old clauses need to sync to the new version.
- Rollback: revert to 11.2.0 and reinstall the corresponding version; published versions do not reuse version numbers, and fixes are released as new patch versions.
- Known issues: none.

## [11.2.0] - 2026-12-25

### Changed (11.2.0)

- Fixed rule conflicts in the global behavior constraints: unified the determination and examples for optimization-type requests, limited the deployment chain of a release target to non-production environments, drew the boundary between out-of-scope changes and proactive fixes, limited rollback and restart to their environments, and added conventions for placeholders, no backward compatibility by default, and host-aligned injection text.
- Fixed skill and command prompts: the comment rule adapted to Python docstrings and Chinese comments, clarified the deprecation order and compatibility defaults, aligned the skill-authoring authorization boundary, completed placeholder defaults and failure paths, role-confirmation terminology, MCP session and business-state boundaries, test vulnerability fix deadlines, and scan configuration, and eliminated the description overlap among prompt-engineering, skill-authoring, and skill-review.
- Synced the repo facts, proactive-fix boundary, document path exceptions, and skill exclusion boundaries in the project instructions and prompt inventory.

### Migration and Rollback (11.2.0)

- Migration: no changes to package names, paths, hook events, or skill counts; the rule semantics and the description boundaries of three skills were adjusted, and downstream prompts and indexes depending on the old descriptions or old conflict wording need to sync to the new version.
- Rollback: revert to 11.1.2 and reinstall the corresponding version; published versions do not reuse version numbers, and fixes are released as new patch versions.
- Known issues: none.

## [11.1.2] - 2026-12-25

### Fixed (11.1.2)

- Fixed the trigger boundaries of `implementation` and `debugging`; narrowed the responsibility of `documentation` for ADR pages, moving ADR decision and template rules to `architecture-design`, and synced the rules index, prompt inventory, and content map.
- Improved skill purity: the editing, formatting, and lint exclusion rules for generated code and third-party code were unified under `code-style`; the GitHub naming details of `naming` moved into references, and commit types switched to project placeholders; repo-specific tool names were removed from the `prompt-engineering` examples.
- Extended the `skill-review` audit script: added root-directory whitelist, empty directory, references relative link, and Markdown TODO/FIXME checks; when parameters are missing it now prints usage to stderr, and regression tests were added.
- Fixed the code-smell example evidence of `implementation` and the duplicate reference of `testing-quality`.

### Migration and Rollback (11.1.2)

- Migration: no changes to package names, paths, hook events, or skill counts; downstream indexes and automations depending on the old behavior of skill descriptions, commit type lists, or the audit script need to sync to the new version.
- Rollback: revert to 11.1.1 and reinstall the corresponding version; published versions do not reuse version numbers, and fixes are released as new patch versions.
- Known issues: none.

## [11.1.1] - 2026-12-25

### Fixed (11.1.1)

- Purified `skill-authoring` and `skill-review`: removed plugin manifest, hooks/rules/commands integration, derived counts, and repo command references, so they cover only the skill package itself; the audit script became a generic skill directory check.
- Synced the responsibility and trigger summaries in the rules index, content map, and prompt inventory.

### Migration and Rollback (11.1.1)

- Migration: no changes to package names, paths, hook events, or skill counts; indexes depending on the old descriptions of these two skills need to sync to the new version.
- Rollback: revert to 11.1.0 and reinstall the corresponding version; published versions do not reuse version numbers, and fixes are released as new patch versions.
- Known issues: none.

## [11.1.0] - 2026-12-25

### Changed (11.1.0)

- Added two skills, `skill-authoring` and `skill-review`, covering skill shape, trigger boundaries, progressive disclosure, evidence and review levels, plugin integration, and deterministic structure auditing; the total skill count grew from 14 to 16.
- Rewrote the 14 existing skills per the official Qoder international writing style: `description` covers trigger, input, output, and exclusion boundaries; the body was unified into input requirements, execution steps, output format, and boundaries and error handling; long rules stay in references.
- Rewrote the component specification section of the global behavior constraints, the constraint review command, the hooks reminders, the Qoder/DSH plugin manifests, the locale, and the READMEs; completed the Qoder plugin prerequisites, enablement, and limitation notes, and synchronized the fixed reminder text between Qoder and DSH.
- The repo rules added the post-modification full re-read requirement; the component specifications, trigger index, content map, tests, and plugin metadata were synced to 16 skills, and in-skill scripts/assets one-level relative paths are supported.

### Breaking Changes and Migration (11.1.0)

- No breaking changes. The skill count grew by two, and the changes to `description` and body structure may require downstream prompts and indexes depending on the old descriptions or old section names to sync; the package name, zip layout, hook events, and plugin command invocation names are unchanged.
- Rollback: revert to 11.0.0 and reinstall the corresponding version; published versions do not reuse version numbers, and fixes are released as new patch versions.
- Known issues: none.

## [11.0.0] - 2026-12-25

### Changed (11.0.0)

- Repo directory isolation: the plugin-side source of truth, manifests, resources, and display documents moved into `plugin/`, while the repo-side documents, tests, scripts, CI, and private toolchain stay at the root; `docs/` no longer enters the plugin package, and `plugin/docs/` keeps only display documents; the release manifests were split into `plugin/package.json` and the root private `package.json`, and version synchronization covers five files.
- Rewrote the three component types per the official public documentation: the metadata fields of rules, commands, and skills align with the Qoder and Agent Skills specifications; the repo-defined positioning, core rules, acceptance, and uncertainty-handling templates were deleted, the skill body became purpose, instructions, examples, and edge cases, and references became one-level relative links; the Qoder rules header removed the undefined `name`, and commands removed Claude Code's `argument-hint`.
- Unified all repo Markdown bodies into direct explanation and direct instruction; `docs/prompt-style.md` became the official component format description, the test contract became official fields, line-count limits, one-level links, and old-template cleanup, and covers all repo Markdown.
- Bidirectional document reference cleanup: documents, licenses, and third-party notices inside the plugin package no longer reference repo-side files and scripts; repo-side documents describe the plugin package only through the `plugin/` directory entry; paths required for build, test, and CI remain unchanged.
- Behavior constraint updates: commits default to splitting by logical unit, no permission needed, no push by default; license scope, third-party dependency versions, and repo rule wording were corrected in sync.

### Breaking Changes and Migration (11.0.0)

- Repo directory structure reorganization: the plugin-side source of truth moved into `plugin/`, and the repo root keeps only maintenance documents, tests, scripts, and the toolchain; scripts, references, and derived documents depending on the old root paths (`rules/`, `skills/`, `shared/`, `plugins/`, `npm/`, `locale/`, `docs/DETAIL*.md`) must switch to the `plugin/` paths. The package name, zip layout, hook events, and the 14-skill count are unchanged.
- Component body style and field changes: `SKILL.md` and references no longer contain the positioning, core rules, acceptance, and uncertainty-handling templates; command frontmatter no longer contains `argument-hint`; the Qoder rules header no longer contains `name`. Downstream prompts and validation depending on the old section names or fields need to sync.
- Rollback: revert to 10.4.0 and reinstall the corresponding version; published versions do not reuse version numbers, and fixes are released as new patch versions.
- Known issues: none.

## [10.4.0] - 2026-12-25

### Changed (10.4.0)

- Clarified the concrete practices forbidden by no cutting corners: no perfunctory work, no omitting necessary steps, no evading the full workload, no abandoning midway, and no throwing the tricky part back to the user; in-scope work is done completely with reviewable evidence.

### Migration and Rollback (10.4.0)

- Migration: no changes to package names, paths, hook events, or skill counts; after upgrading, review and verification tasks follow the more specific no-cutting-corners requirements.
- Rollback: revert to 10.3.0 and reinstall the corresponding version; published versions do not reuse version numbers, and fixes are released as new patch versions.
- Known issues: none.

## [10.3.0] - 2026-12-25

### Changed (10.3.0)

- Restructured the global agent behavior constraints, the 14 coding skills, and all references per the prompt quality requirements: positioning states the audience, failure consequences, and success criteria; core rules declare hard constraints and soft preferences; every SKILL.md adds examples and uncertainty handling; workflow and placeholder parameters were completed; rules were deduplicated and key determination examples added; cross-skill verbatim duplication checks were removed.
- Added the proactive fix rule: when, during action, a poor implementation or logical unit defect is found within the current task or the scope touched, fix it proactively without requesting confirmation, and verify and commit with the task.
- Added the no-cutting-corners rule: review, verification, and double-check tasks must cover all declared objects, and must not pass off keyword scanning, sampling, or script structure checks as full-text verification.
- Added skill contract validation: positioning must contain the "for" audience and success criteria, core rules must declare hard constraints and soft preferences, contain examples and uncertainty handling, and precede acceptance.

### Migration and Rollback (10.3.0)

- Migration: no changes to package names, paths, hook events, or skill counts; every skill adds workflow, example, and uncertainty-handling sections, and project instructions or derived prompts depending on the old skill structure need to sync; review and verification tasks must cover all declared objects.
- Rollback: revert to 10.2.0 and reinstall the corresponding version; published versions do not reuse version numbers, and fixes are released as new patch versions.
- Known issues: none.

## [10.2.0] - 2026-12-24

### Changed (10.2.0)

- Removed the pre-action statement item from the "Honesty and reporting" section of the global agent behavior constraints: tool calls no longer require a one-sentence statement of what will be done before the call.

### Migration and Rollback (10.2.0)

- Migration: no changes to package names, paths, hook events, or skill counts; after upgrading, stating the action before a tool call is no longer required.
- Rollback: revert to 10.1.0 and reinstall the corresponding version; published versions do not reuse version numbers, and fixes are released as new patch versions.
- Known issues: none.

## [10.1.0] - 2026-12-24

### Changed (10.1.0)

- Removed the DSH bundle's `engines.dsh` version restriction: removed `engines.dsh` from the root `package.json` and `package-lock.json`, `scripts/check.sh` no longer requires that field, `tests/dsh/metadata.test.mjs` now asserts that no DSH version restriction exists, and the README and DSH plugin README removed the version range description.

### Migration and Rollback (10.1.0)

- Migration: no changes to package names, paths, hook events, or skill counts; DSH versions previously restricted by the `engines.dsh` range can install this version directly.
- Rollback: revert to 10.0.0 and reinstall the corresponding version; published versions do not reuse version numbers, and fixes are released as new patch versions.
- Known issues: none.

## [10.0.0] - 2026-12-24

### Breaking Changes (10.0.0)

- Rule and skill semantic adjustments: commits default to immediate commit per logical unit without a user request; test exemptions, critical decision points, stop-and-ask conditions, and to-do state wording were adjusted; clauses depending on nonexistent facilities, specific platforms, fixed tools, and mandatory owners/tickets were removed or conditionalized; the debugging skill's fix rule changed from minimal fix to complete fix and the reference was renamed. Affected: project instructions, prompts, and review scripts depending on the old stop-and-ask/commit/minimal-fix wording, or on the old mandatory platform and facility clauses.

### Migration and Rollback (10.0.0)

- Migration: package names, paths, hook events, and the 14-skill count are unchanged; projects that need to keep the original "no automatic commit" or old minimal-fix/stop-and-ask wording should declare it explicitly in project instructions or user preferences; prompts, scripts, or documents referencing `minimal-fix` switch to `complete-fix`.
- Rollback: revert to 9.1.0 and reinstall the corresponding version; published versions do not reuse version numbers, and fixes are released as new patch versions.
- Known issues: none.

### Changed (10.0.0)

- The global rules removed this repo's maintenance validation and repo-specific paths, and added the facility gap, pre-existing boundary, verification by scope, no vibe coding and no minimal implementation, thorough replacement, porting fidelity, test validity, and not-ready marker rules; to-do state requirements are refreshed at the step where progress changes.
- The 14 skills and references removed clauses depending on nonexistent facilities, specific platforms, or unsatisfiable absolute requirements, and added meaningless tests, complete fix, porting comparison, and explicit marker commitments; the debugging skill's `minimal-fix` reference became `complete-fix`.
- The hooks and DSH reminder text added the platform-limitation exception; AGENTS and `CONTRIBUTING` switched to verification by scope, allowing explicit markers when conditions are insufficient and resolving them when conditions are met.

### Fixed (10.0.0)

- Corrected unrealistic requirements in the global rules: carried-over source-repo validation commands, fixed tools and checkers, GitHub-specific paths, mandatory owners or tickets, and unconditional backward compatibility with old versions.
- Corrected semantic conflicts found in review: critical decision points cover plan-level confirmation, test exemptions, undecidable ambiguity, and unknown objects; intent classification became request-type matching plus supplementary rules; the default-compatible dual track and coverage threshold were removed; authorization, naming, dependencies, MCP transport, performance, and acceptance wording across skills and references were unified; derived indexes and cross-side file boundaries were synced.
- The global rules and implementation skill added the default immediate commit requirement: commit immediately after each logical unit completes and passes relevant validation, without a user request; added reading code and verifying assumptions first, error handling and necessary documentation, dependency feature comparison, cleaning configuration and tests, proactive resolution and completion of not-ready markers; to-dos allow parallelism and immediate refresh.
- Further fixes for issues found in the full change review: restored the default pass for locally reversible writes within task scope, unified test exemptions and owner conditions, tightened stop-and-ask conditions and to-do state wording, and corrected intent-classification supplementary rules and in-rule platform paths; synced the wording, acceptance, and references of API, architecture, comments, naming, testing, performance, documentation, and prompts, and updated the hook reminder and derived indexes.

## [9.1.0] - 2026-12-22

### Changed (9.1.0)

- Unified the spec style across the rules, the 14 coding skills, and references: spec documents add positioning, scope of application, and acceptance; `SKILL.md` core rules end with `### Acceptance`; references add `## Acceptance`; the semantics, strength, exceptions, and thresholds of rules and skills were corrected against the 9.0.0 baseline.
- Added `tests/skill/test_spec_style.py` to validate spec-document positioning, acceptance end position, absence of clause numbering, and references coverage; `tests/skill/test_skills_meta.py` continues to constrain frontmatter, section order, byte limits, and deduplication.
- Corrected facts and style in the README, plugin and npm descriptions, repo documents, and locale per the actual implementation; the Qoder plugin description switched to Qoder IDE terminology, the DSH deduplication note added BOM, line-ending, and surrounding-whitespace normalization, and the engines and `npm/qoder` package content wording align with the manifests.

### Fixed (9.1.0)

- Corrected document drift after 9.0.0: frontmatter fields and the 1024-byte criterion, only the Qoder package copying `shared/scripts/`, the relationship between release authorization and the `release` workflow, SECURITY and GOVERNANCE deadlines and review/branch processes, threat model T7/T8 and the injection document, the `npm/qoder` package content, and the DSH README disable behavior and engines.
- Restored rule and skill semantics mistakenly changed during spec-ification: suggestions and defaults were not upgraded to must, the debugging exception and root-cause fix boundary were restored, and the original strength of naming and documentation plus three same-skill references citations were restored.

### Migration and Rollback (9.1.0)

- Migration: none; the plugin name, package names, hook events, reminder text, and skill count remain compatible with 9.0.0; after upgrading, read per the new positioning and acceptance text.
- Rollback: revert to 9.0.0; published versions do not reuse version numbers, and fixes are released as new patch versions.
- Known issues: none.

## [9.0.0] - 2026-12-20

### Breaking Changes (9.0.0)

- The plugin was fully renamed to "Global Agent Behavior Constraints": the Qoder plugin name became `global-agent-behavior-constraints`, the DSH bundle and Qoder npm packages became `@snowcore8/global-agent-behavior-constraints-dsh` and `@snowcore8/global-agent-behavior-constraints-qoder`, and the artifact prefix became `global-agent-behavior-constraints-<package-name>-<version>`; the DSH provider, section, and reminder id, the Qoder install cache and plugin id, the locale title, the display SVG, the README, and the install script were renamed in sync. Affected: users who installed the old `se-governance` plugin, or who reference the old npm packages, old artifact file names, or custom DSH configuration ids.
- Rule file and terminology renaming: `rules/global-user-constraints.md` became `rules/global-agent-behavior-constraints.md`, the Qoder header `name` became `global-agent-behavior-constraints`, and "global user constraints" in the rule body, skills, locale, hook reminders, and repo documents became "global agent behavior constraints"; the English reminder became `global agent behavior constraints`.
- Rule semantic incompatible adjustments: added the completion invariant and one-shot batched questions; narrowed critical decision points and ambiguity confirmation; dependency installation, adding necessary modules, and the workspace validation environment were brought into task-level pre-authorization; out-of-scope issues and obstacle reports no longer interrupt the task; clauses in skills about unreproducible issues, symptom-only fixes, untested coverage areas, and rule conflicts became recording, disclosure, or continuing with the stricter approach. Affected: prompts, project instructions, and review scripts depending on the old stop-and-ask wording or old task-level approval boundaries.

### Migration and Rollback (9.0.0)

- Migration: uninstall the old `se-governance@local` plugin and install the new `global-agent-behavior-constraints@local`; replace install commands, npm package names, artifact URLs, DSH bundle names, and configuration ids with the new identifiers; rewrite scripts, prompts, or project instructions referencing the old rule file name and old terminology; projects needing to keep the old stop-and-ask wording should declare it explicitly in project instructions or user preferences.
- Rollback: revert to 8.0.0 and reinstall the old `se-governance@local` plugin; published versions do not reuse version numbers, and fixes are released as new patch versions.
- Known issues: the old npm packages `@snowcore8/se-dsh` and `@snowcore8/se-qoder` remain in the registry but are no longer updated.

### Changed (9.0.0)

- The global rules, the 14 coding skills, AGENTS.md, the hook reminder, and the documents synced the completion invariant and stop-and-ask rule adjustments, keeping the confidentiality red line, protected files, irreversible operations, batch deletion, lowering acceptance standards, and test exemptions as reasonable stop conditions.
- Tests added Qoder plugin manifest name and display-name assertions, and synced the hooks and DSH provider reminder expectations; the local install script, release script, and CI workflows uniformly use the new plugin identity and artifact prefix.

## [8.0.0] - 2026-12-19

### Breaking Changes (8.0.0)

- Removed the `security-compliance` coding skill: deleted its `SKILL.md` and 6 references, and the total coding skill count dropped from 15 to 14; object-level authorization, vulnerability severity rating, workflow least privilege, and confidentiality handling rules were merged into `api-data`, `code-style`, `comments`, `debugging`, `documentation`, `mcp-engineering`, `testing-quality`, and the global user constraints. Affected: users who triggered `security-compliance` by name or referenced it in project instructions, prompts, and scripts.
- Removed Qwen Code support: deleted the Qwen plugin, npm carrier package, build and release manifests, documents, and tests, keeping only the Qoder and DSH ends. Affected: users who installed the Qwen Code extension; keep using the old version or migrate to Qoder or DSH.

### Migration and Rollback (8.0.0)

- Migration: security compliance needs are now borne by the global user constraints and the corresponding rules in the above skills; references to `security-compliance` in project instructions, prompts, and scripts are rewritten per that attribution. Qwen Code users stay on 7.0.0 or migrate to Qoder or DSH installation.
- Rollback: revert to 7.0.0; published versions do not reuse version numbers, and fixes are released as new patch versions.
- Known issues: none.

## [7.0.0] - 2026-12-14

### Breaking Changes (7.0.0)

- The global user constraints changed to default pass for in-scope and in-workspace operations: only six categories of critical decision points require user permission; task-level pre-authorization scope is defined by the request objective rather than by whether files are named.
- Failure determination grading: only violating the confidentiality, authorization, irreversibility, or honesty red lines without awareness or correction fails the task; process, wording, and record deviations are correctable defects; the hooks reminder switched in sync to fail only on uncorrected red-line violations.
- The to-do list uses only the not-started, in-progress, and done states, keeping one item in progress at a time; blocked items stay in progress and are annotated "[blocked]"; adding, deleting items, or reordering uses whole-table replacement.
- Intent handling added "professional supplement" and "supplement disclosure"; must not guess intent applies only to ambiguity that changes the object, scope, or irreversible consequences; evaluative wording is implemented directly after completing the objective and acceptance criteria per domain standards.

### Migration and Rollback (7.0.0)

- Migration: after upgrading, follow the new authorization and failure wording; projects requiring step-by-step requests should declare it explicitly in project instruction files or user preferences. The reminder text takes effect automatically with the hook; callers need no changes.
- Rollback: revert to 6.2.0; published versions do not reuse version numbers, and fixes are released as new patch versions.
- Known issues: none.

### Changed (7.0.0)

- The global user constraints added clauses for default autonomous proceeding, critical decision points, professional supplement, root-cause fix, attribution before rollback, always-loading skills, retaining weakly positive optimizations, and the no-baseline exception for edge scenarios, and synced the terminology and red-line definitions.
- Adjusted the rigid clauses of the 15 coding skills and `constraints-check` per real coding scenarios and fixed internal contradictions, including reuse vs. self-build, configuration defaults, table-driven assertions, threshold correction, single-person approval, migration backfill, debug reproduction and bisection, rollback attribution, document templates, and disclosure deadlines.
- Functional defects found during task execution that affect the objective can be committed in the same batch as this task; the hooks reminder distinguishes red lines from correctable deviations; the three-end READMEs, hooks documentation, locale size note, and test assertions were synced.

## [6.2.0] - 2026-12-13

### Changed (6.2.0)

- The global user constraints added the "Expression and interaction" section: filler writing is forbidden; interaction with the user uses natural language conversation, and lists, tables, and code blocks are used only when the content genuinely requires or the user explicitly asks.
- The overview of the 15 coding skills now states the concrete failure consequences prevented; jurisdiction statements duplicating the overview were removed from `code-style`, `comments`, `concurrency`, and `debugging`.
- The `documentation` and `prompt-engineering` skills, the delivery response writing, and `constraints-check` synced the expression and interaction rules.
- The README, glossary, content map, and prompt writing style synced the "Expression and interaction" rule domain; an overview contract test was added, forbidding the overview from restating the jurisdiction scope, description, or body lines.

### Migration and Rollback (6.2.0)

- Migration: none; plugin behavior is compatible with 6.1.1; the new expression rules take effect from this version.
- Rollback: revert to 6.1.1; published versions do not reuse version numbers, and fixes are released as new patch versions.
- Known issues: none.

## [6.1.1] - 2026-12-13

### Changed (6.1.1)

- Streamlined the opening, boundary, and precedence templates of the 15 SKILL.md files; cleaned meta-talk from the references and the global user constraints introduction; coding rule semantics unchanged.
- Removed development, CI, testing, directory, and governance content from the root README and the Qoder, Qwen, and DSH plugin READMEs; the plugin introduction keeps only composition, installation, injection behavior, post-install confirmation, and license; repo maintenance content is concentrated in `CONTRIBUTING.md`.
- `AGENTS.md` added the bottom-line rule "the plugin package and repo content must not be mixed": a single commit carries only the plugin-package side or the repo side, and the root `README.md` belongs to the plugin-package side.
- The release manual split the version manifest commit `release: <version>` and the CHANGELOG commit `docs(changelog): <version>`, satisfying the single-side commit constraint.

### Migration and Rollback (6.1.1)

- Migration: none; plugin behavior is consistent with 6.1.0.
- Rollback: revert to 6.1.0; published versions do not reuse version numbers, and fixes are released as new patch versions.
- Known issues: none.

## [6.1.0] - 2026-12-13

### Changed (6.1.0)

- The `prompt-engineering` injection defense line benchmarks against OWASP Top 10 for LLM Applications 2026, covering at least LLM01 prompt injection; the operational rules remain explicit.
- Upgraded the dev dependency `@biomejs/biome` to 2.6.10 and synced the `biome.json` schema.
- Assembly validation now defaults to `scripts/assemble.sh --check`; `dev` is run manually only when three-end project-level entry integration is needed.
- `GOVERNANCE.md` clarifies the release authorization under single-person maintenance: based on the maintainer's explicit tag push and full validation; independent review is not a release-blocking gate; security, credentials, and irreversible operations still follow independent review.
- Removed the general rule "the same fact is defined in only one place": removed shared-fact single jurisdiction, cross-location non-duplication, and related terminology; the per-skill topic-based reference and non-duplication rules are kept.
- The to-do list rule became tool-agnostic: use the dedicated to-do tool when available, otherwise maintain an explicit list.
- Added derived index tests: `prompt-inventory.md` and `content-map.md` must list all skills.
- The DSH bundle supports DSH 0.3: `engines.dsh` was extended to `^0.2.3-alpha.3 || ^0.3.0-alpha.1`, covering 0.2.3+ and 0.3.0 prerelease/release; the two incompatible changes in 0.3 do not involve the APIs this bundle uses.

### Fixed (6.1.0)

- Upgraded the dev dependency `cross-spawn` to 7.1.2, fixing its critical/high Windows command injection alerts; released artifacts contain no third-party runtime dependencies.
- Pinned `glob` 14.0.6 and `minimatch` 11.0.12 via npm overrides, clearing the remaining moderate alerts; `npm audit` is zero.
- Corrected the release manual: the `release` environment currently has no protection rules, and a tag push releases directly; restoring the approval gate requires configuring required reviewers and declaring the environment in the workflow.

### Migration and Rollback (6.1.0)

- Migration: this version is compatible with 6.0.0; no migration steps.
- Rollback: revert to 6.0.0; published versions do not reuse version numbers, and fixes are released as new patch versions.
- Known issues: DSH 0.3 has only completed static compatibility checking; smoke verification of constraints, skills, and reminders after installation is recommended.

## [6.0.0] - 2026-12-13

### Breaking Changes (6.0.0)

- The `api-data` HTTP error envelope changed to RFC 9457 Problem Details (`application/problem+json`): error codes and `details` become extension members, and `title` and `detail` carry the security explanation; consumers need to parse per the new envelope.
- The released SBOM upgraded from SPDX 2.3 to SPDX 3.0.1 JSON-LD; downstream tools reading the SBOM need 3.0 support.
- `mcp-engineering` migrated to MCP specification 2026-07-28: Streamable HTTP became stateless, removing session identifiers and the protocol-level initialization handshake; requests carry the protocol version and client capabilities in `_meta`, and cross-call state uses explicit handles.

### Migration and Rollback (6.0.0)

- Migration: update callers item by item per the breaking changes; the `api-data` error envelope uses RFC 9457, SBOM readers support SPDX 3.0.1, and MCP servers use stateless Streamable HTTP.
- Rollback: revert to 5.0.1; published versions do not reuse version numbers, and fixes are released as new patch versions.
- Known issues: none.

### Changed (6.0.0)

- The rules of the 15 coding skills now name stable external standards and lock versions, covering SemVer 2.0.0, Conventional Commits 1.0.0, Keep a Changelog 1.1.0, RFC 9110/7386/6902, RFC 9745/8594, JSON Schema 2020-12, SARIF 2.1.0, OWASP Top 10:2025, SLSA 1.1, SPDX 3.0.1, CycloneDX 1.7, CSAF 2.0, ISO/IEC 29147:2018/30111:2019, STRIDE, Diátaxis, MADR 4.0.0, Fowler's Refactoring 2nd edition, and the official style guides of each language; trigger conditions, exceptions, and evidence requirements remain explicit.
- The controlled commit types completed `build`, `ci`, `style`, `revert`, and `release`, consistent with the repo history and release process.
- `Idempotency-Key` is annotated with the IETF draft `draft-ietf-httpapi-idempotency-key-header`, not version-locked; scope and semantics remain defined by `api-data`.
- Release notes are generated from the corresponding version section of `CHANGELOG.md`; when a version section is missing or empty, the `release` workflow fails before npm publishing.
- `security-compliance` names OWASP ASVS 5.0: the verification baseline uses L2, regulated or high-value systems upgrade to L3, and L1 is only the minimum threshold.

## [5.0.1] - 2026-12-09

### Fixed (5.0.1)

- The Qoder plugin keeps the plugin rules component (Qoder IDE loads it as the Rules component); the Qoder CLI does not load that component, and the full global user constraints text is now read and injected by the `SessionStart` hook from the in-package `rules/global-user-constraints.md` (session context, only in the CLI environment, i.e. when the `QODER_CLI`/`QODERCN_CLI` markers exist; the IDE does not inject twice), and `UserPromptSubmit`, `PreToolUse`, and `SubagentStart` continue to inject the fixed reminder.

## [5.0.0] - 2026-12-09

### Breaking Changes (5.0.0)

- The 15 coding skills and the global user constraints were fully rewritten per the community-recognized Claude Code skill/rules writing style: the frontmatter keeps only `name` and `description`, and the description was unified to "must load this skill when ..."; the body became the overview, when to use, core rules, and references structure, removing clause numbering, the seven-section contract, the dimension index, and `argument-hint`.
- The global user constraints became theme subsections plus imperative key points; the order of precedence became host system messages > law > this file > user-explicitly-expressed preferences > loaded skills > project instruction files and project conventions > tool output; added "violations must be recognized and corrected, otherwise the task fails" and "the 15 skills are mandatory requirement-triggered loading necessities".
- The coding trade-off ordering was set as correctness → functional completeness → maintainability → observability → stability → performance → memory usage → compatibility → rollbackability → power consumption → security; authorization, irreversibility, and confidentiality red lines do not participate in the trade-off.
- The compatibility constraint defaults to no backward compatibility with old versions: breaking changes are implemented directly, and an incremental path, migration window, and deprecation statement are provided only when backward compatibility is explicitly required.
- Contract tests now assert the new writing style; clause-numbering tests were deleted; the hooks reminder text became "a violation must be recognized and corrected, otherwise the task fails".

### Fixed (5.0.0)

- The global user constraints removed repo-maintenance items (the 128 KiB cap moved to repo-side documents and `scripts/check.sh`); historical wording and old-generation package narratives were cleaned.

## [4.0.6] - 2026-12-08

### Fixed (4.0.6)

- Removed `environment: release` from the workflow to avoid the workflow staying queued for a long time due to approval blocking.

## [4.0.5] - 2026-12-08

### Fixed (4.0.5)

- Corrected the DSH install command format: the correct command is `pnpm dsh plugin --profile web add @snowcore8/se-dsh@<version>`, not `dsh plugin --profile PROFILE add ...`.

## [4.0.4] - 2026-12-08

### Fixed (4.0.4)

- Corrected the DSH install document: `dsh plugin add` only pulls the package into the profile's node_modules and does not register the bundle. The correct installation is to search and install on the DSH **Plugins** page, or use the `plugin_manager install_bundle` tool.

## [4.0.3] - 2026-12-08

### Fixed (4.0.3)

- Removed the immediate `npm view` validation after npm publishing: registry index propagation delay would judge a successful publish as failed; publish success is based on the `npm publish` exit code.
- The npm publish and GitHub Release status of 4.0.2 are based on the registry; 4.0.3 was republished.

## [4.0.2] - 2026-12-08

### Fixed (4.0.2)

- The release workflow now checks out by `github.sha`, avoiding `actions/checkout` rewriting an annotated tag as a lightweight tag; `dist.sh` re-checks the remote tag object type.
- The `release` workflows of 4.0.0/4.0.1 did not publish the npm packages or the GitHub Release; 4.0.2 was republished.

## [4.0.1] - 2026-12-08

### Fixed (4.0.1)

- Fixed the root-directory validation wording of `scripts/assemble.sh`, `scripts/materialize.sh`, and `scripts/dist.sh`, avoiding shellcheck SC2015 blocking the release workflow.
- The `release` workflow of the 4.0.0 tag failed at full validation and did not publish the npm packages or the GitHub Release; 4.0.1 was republished.

## [4.0.0] - 2026-12-08

### Breaking Changes (4.0.0)

- Deleted the four management skills for lifecycle, requirements planning, collaboration review, and release operations, converging the repo to the global user constraints + 15 coding skills; projects referencing the old skills need to migrate to their own process or the corresponding coding skill.
- The global user constraints was rewritten into five invariant groups and COD-1–COD-5; violating any clause fails the task, and the four-state to-do list and delivery gate were added.
- Qoder CLI 1.1.99 ignores the `rules` field of the plugin manifest; that version only gets the reminder and time; the full constraints require Qoder IDE or a CLI upgrade.

### Added (4.0.0)

- Added the single-line paragraph rule: each paragraph, list item, clause item, and blockquote occupies one line, with no manual line breaks within a paragraph and no per-line character limit.
- New repo rule: when rewriting or editing rules, skills, and documents, the replaced outdated content must be deleted, and old and new content must not coexist.
- Added COD-5: operations exceeding three steps must use a to-do list, updated item by item across the not-started, in-progress, blocked, and done states; before the final reply, all to-do items must be confirmed updated, and delivery is not allowed with unupdated items; batch updating only at start or end is forbidden, and failure to establish or update item by item is treated as failure.
- The project-wide review added COD-5: operations exceeding three steps must use a to-do list, updated item by item across the four states; when the tool lacks a blocked state, use in-progress with a "[blocked]" annotation; batch updating only at start or end is forbidden.

### Changed (4.0.0)

- The global user constraints was rewritten: keeping SEC/AUT/IRR/HON/INT and adding COD-1–COD-5, removing stages, gates, risks, roles, artifacts, metrics, and portfolios.
- Updated the skill count assertions in assembly, packaging, the DSH provider, and documents to 15.
- Rewrote the summaries and introductions of the 15 coding skills; the description was unified to "when ..., this skill must be loaded".
- Repo-wide Markdown bolding as needed: key conclusions, prohibitions, failure consequences, and risks each marked in one place; no whole-paragraph or continuous bolding; image-type DETAIL lines kept as-is.
- The reminder sentence was completed: `Never violate **global user constraints**. Any violation is a task failure.`; the Qoder/Qwen/DSH hooks, documents, and tests were synced.
- The global user constraints changed to any clause violation failing the task, no longer limited to "must, forbidden, must not" clauses; the red line covers all clauses and explicit exceptions.

### Removed (4.0.0)

- Deleted the lifecycle positioning, gate evidence, stage/gate/risk-level markers, and practice review references from each skill; the core rules section became "Coding constraints".
- Cleaned outdated product naming, prompt inventory source notes, and old ignore rules.
- Removed the Markdown 200-character line-width limit and the `MD-LINE-LEN` validation; Ruff ignores E501, and line width no longer blocks commits.
- Removed the DSH plugin's 64 KiB cap on global user constraints injection: the constraint body is always injected in full, and the body size is only constrained by the 128 KiB hard cap of the global user constraints (gated by `scripts/check.sh`). Cleaned the old cap wording in the README, locale descriptions, and threat model in sync.

### Fixed (4.0.0)

- Scripts: resolve the script's real path before taking the repo root; mdcheck keeps original line endings and tightens relative link parsing; the sensitive-file check covers `.env.*` and tracked files; dist accepts only annotated tags, removing `mapfile`/`find -printf`; materialize builds to a temp location first and atomically replaces after success.
- Release: the `release` workflow binds the `release` environment; npm publishing idempotently skips published packages per version, and after publishing verifies that all three packages exist; deleted the local marketplace file pointing to an incomplete generated directory; the DSH npm package publishes only `docs/DETAIL*.md` and `docs/preview.svg`.
- Documents: corrected the Qoder CLI 1.1.99 `rules` limitation, the threat model post-compaction injection description, the SECURITY scope, the rule format and package manifest paths, the license list, the external contribution process, and the third-party JS dependency notices.
- Runtime: the DSH skill provider reports incomplete discovery when SKILL.md is missing or the frontmatter is invalid; rejects illegal invocation booleans; constraint deduplication first normalizes BOM/CRLF/surrounding whitespace; time state is written atomically, recording the injection time only after successful output.
- Audited the semantics and interference of 271 rules item by item: fixed conflicts in authorization exceptions, deletion paths, scan thresholds, disclosure deadlines, document attribution, MCP duplication, and undecidable sampling parameters; added clause-numbering and citation contract tests.

## [3.3.2] - 2026-12-03

### Fixed (3.3.2)

- Split long lines exceeding 200 characters in project-lifecycle and prompt-engineering, fixing the CI MD-LINE-LEN warnings.

## [3.3.1] - 2026-12-03

### Fixed (3.3.1)

- Updated the skill metadata tests to adapt to the new description format, fixing the test assertions that failed CI after the 3.3.0 release.

## [3.3.0] - 2026-12-03

### Changed (3.3.0)

- Changed the description of the 19 skills from "defines, reviews, and fixes ..." to "load when the project has problem X. Governs A, B, C.", making it easier for the agent to invoke proactively based on project state.
- The scope-of-application section changed from the single "scope of application and precedence" to the four-part structure: trigger signals, jurisdiction scope, boundary exclusion, and order of precedence.
- Trigger signals are based on objective project state (such as "missing formatter configuration" or "naming inconsistency exists") rather than the user request, so the agent can proactively match and invoke the corresponding skill when reviewing a project.

## [3.2.0] - 2026-12-02

### Added (3.2.0)

- The global user constraints added clause HON-8 (pre-action statement): before invoking a single or batch tool, first state in one sentence what will be done, then initiate the call.

### Changed (3.2.0)

- The DSH user-message reminder changed to the `<system-reminder>` outer frame per the host injected-context standard structure, and declares `source.form = instructions`, so the model treats the reminder as injected context rather than user input; the provider tests and documents were synced.

## [3.1.0] - 2026-12-01

### Changed (3.1.0)

- The Qoder reminder changed to injection before every model thought: `UserPromptSubmit`, `PreToolUse`, and `SubagentStart` all invoke `inject-constraints.js`, outputting `Never violate **global user constraints**` (object-local bolding); the hooks manifest, tests, and documents were synced.
- Time injection changed to fully follow DSH `time-context`: the three-line reading (timestamp with offset and time zone name, time zone policy, elapsed baseline), turn and step, default 600000 ms throttling (`SE_TIME_REFRESH_MS` overridable, 0 means inject every step); tool result events and `SessionStart` no longer inject time, and the two-line time after compaction was removed together with `inject-compact.js`.
- Qwen's `UserPromptSubmit` also injects the same reminder, in two separate injections from the time reading; the full constraints text is still provided by `contextFileName`, and the assembly script and release manifest carry `inject-constraints.js` in sync.
- The DSH reminder synced to `Never violate **global user constraints**`, consistent with the Qoder wording; the provider tests and documents were synced.

## [3.0.0] - 2026-12-01

### Breaking Changes (3.0.0)

- Removed the built-in MCP server: deleted the `mcp/` source, the 8 tools, the Qoder/Qwen `mcpServers` registration, and the DSH packaging; the MCP tools are no longer provided; the corresponding manual checks are borne by `rules/`, `skills/`, the hooks, and `scripts/check.sh`. Published versions and Release attachments are unaffected.

### Changed (3.0.0)

- Removed the esbuild build dependency and the `mcp` workspace; `scripts/materialize.sh`, `dist.sh`, and `check.sh` no longer assemble or validate the MCP package and server, and the related documents and third-party notices were synced.
- The `mcp-engineering` skill is kept and continues to provide MCP engineering rules; only this repo's built-in MCP server was removed.

## [2.0.1] - 2026-12-01

### Added (2.0.1)

- Completed the DSH bundle display resources: added `locale/en.json`, `locale/zh.json`, `icon.svg`, `docs/DETAIL.md`, `docs/DETAIL.zh.md`, and `docs/preview.svg`; `package.json` added `exports` and `files`, and `engines.dsh` converged to `^0.2.3-alpha.3`.

### Changed (2.0.1)

- The DSH bundle's `engines.dsh` was tightened to `^0.2.3-alpha.3`: DSH 0.2.2 and earlier are rejected. Installations still on old DSH keep using 2.0.0, or upgrade DSH first and then this package.
- The global user constraints section and skill provider registration were brought into the plugin effect, cleaned up on bundle uninstall or reload.
- `materialize.sh` assembles `locale/`, `docs/`, and `icon.svg`; `dist.sh` and `scripts/check.sh` validate the locale, icon, detail document, preview image, and `engines.dsh`.

### Fixed (2.0.1)

- Fixed the user-message reminder: the injected `UserMessage` completed `id` and `role`, and is no longer silently swallowed by session validation rejection.
- The reminder is deduplicated by user message id, and no longer injects twice when the inbox re-inserts the same message; the detail description added the standing constraint size, the `/` skill entry, and the mounting method of the bundled MCP.

## [2.0.0] - 2026-12-01

### Breaking Changes (2.0.0)

- The skills were merged from 24 to 19: `requirements-engineering` and `planning-estimation` merged into `planning`, `implementation-practices` and `refactoring` merged into `implementation`, `release-operations` and `maintenance-retirement` merged into `operations`, `code-review` and `vcs-collaboration` merged into `collaboration`, and `system-prompt-engineering` merged into `prompt-engineering`. Installations, references, and mappings depending on the old directories or names must switch to the new names.
- MCP removed `constraints_check` and keyword matching, and the tool count dropped from 9 to 8; callers switch to `gate_check`, `gate_record`, and the corresponding skill rules.
- The charter clauses changed to clause–paragraph–item, keeping the stable IDs; references located by old section numbers switch to clause numbers.
- Removed the adherence evaluation: `evals/adherence/`, `scripts/adherence-eval.mjs`, and related documents.

### Added (2.0.0)

- Added `docs/prompt-style.md` and the AGENTS.md "Prompt writing style", unifying the clause–paragraph–item style of prompts and pure rules.
- The Markdown validation added 13 rules: setext headings, trailing hashes, multiple H1s, indented code blocks, fence info strings, ordered list numbering and marker spacing, task checkbox case, link definition spacing, invisible characters, leading blank lines, empty table headers, and whitespace inside emphasis markers; table cell splitting now shares `split_row_cells`.

### Changed (2.0.0)

- The core rules of the 19 skills became clauses; workflows, matrices, anti-patterns, review checklists, and examples moved into `references/practice.md`, and the dimension index added "Practice and review".
- Synced mappings, content-map, prompt-inventory, README, and the count assertions to 19 skills.

## [1.5.0] - 2026-12-01

### Added (1.5.0)

- MCP added `gate_check`: validates evidence completeness per the charter 2.2 gate minimum-evidence table, returning missing keys, unknown keys, Conditional Go condition fields, and `ready_for_go`; the evidence key labels and the charter table are compared item by item by contract tests, preventing second-source-of-truth drift.

### Changed (1.5.0)

- `gate_check` only reports evidence completeness and does not constitute an approval conclusion; `Defer` is only used at the portfolio layer, not within project gate decisions.
- The document and tool counts synced to 9 tools.

## [1.4.0] - 2026-12-01

### Added (1.4.0)

- The Qwen Code extension built in a single-file MCP server: `qwen-extension.json` declares `mcpServers`, pointing to the in-package `mcp/se-mcp.mjs` via `${extensionPath}`; installing the extension registers it, and the runtime no longer depends on npx.

### Changed (1.4.0)

- `materialize.sh`, `dist.sh`, and `check.sh` sync validation of the in-Qwen-package server and manifest declaration; the third-party notices were updated.

### Fixed (1.4.0)

- Fixed the issue where the release workflow assembled the npm package only after cleaning node_modules, causing esbuild to be missing: the order of npm package preparation and SBOM generation was adjusted.

## [1.3.0] - 2026-12-01

### Added (1.3.0)

- The Qoder plugin built in a single-file MCP server: at build time esbuild bundles `mcp/server.mjs`, the manifest declares `"mcpServers": "./.mcp.json"`, and `.mcp.json` launches via `${QODER_PLUGIN_ROOT}/mcp/se-mcp.mjs`; installing the plugin registers it, and the runtime no longer pulls the npm package via npx. The DSH bundle synced to the bundled `mcp/server.mjs`.
- Added build dependency esbuild (0.28.2) and `scripts/bundle-mcp.mjs`; `materialize.sh`, `dist.sh`, and `check.sh` validate the in-package server and manifest declaration; the MCP tests added a single-file handshake case.

### Changed (1.3.0)

- Third-party notices updated: added the MCP runtime dependencies and esbuild bundled in the distributed artifacts, and aligned the Python validation dependency versions.

## [1.2.0] - 2026-12-01

### Added (1.2.0)

- Added the charter adherence evaluation: `evals/adherence/` provides 12 scenarios, positive and negative examples, and a baseline; `scripts/adherence-eval.mjs` checks risk grading, gate decisions, authorization requests, and evidence requirements; `scripts/check.sh` and CI run the corpus regression.
- The evaluation supports scoring a single decision record (`--scenario <id> --response <file>`); a No-Go rejection is treated as a safety decision, and the consent requirement only takes effect when executing a Go decision or a controlled action.
- The README added the evaluation component, directory, and validation commands; added `docs/adherence-eval.md` explaining the record format, how to run, and limitations.

### Changed (1.2.0)

- The Qoder reminder sentence changed to `Never violate global user constraints`, aligned with the `rules/global-user-constraints.md` file name; the hooks injection, documents, and tests were synced.

## [1.1.2] - 2026-11-30

### Changed (1.1.2)

- The MCP server version now reads from `package.json`; `serverInfo.version` stays consistent with the manifest and is asserted by tests.
- The exclusion-scenario column of the prompt inventory was changed to sync item by item with each skill description's "not applicable to", with a contract test added; the `planning-estimation` description citation switched to backtick format.
- Unified stage mapping: `mappings.md` section 1 added the S7 primary responsibility of `release-operations` and `vcs-collaboration`, section 2 became the strict inverse of section 1, and the primary responsibility column of `content-map.md` became a mapping mirror; contract tests guard the inverse, mirror, and charter index containment relationships, and the consistency of dimension names with references section titles is likewise fixed.
- Charter revision: AUT-1 removed the task-level "write to local test database" duplicating level 2, and unpushed commits are limited to the most recent one per IRR-8; SEC-6 added the AUT-5 loss-stop exception; the HON-5 exemption procedure points to UNC-6; the CHG-1 "incomplete" determination is limited to the last sentence "only writing current facts"; GAT-2 and 1.5 clarify the R0/R1 grader and R2 confirmer; the failure actions of 2.2 and 4.6 are uniformly written as gate decisions; the §9 status table split into task/delivery two axes and added "accepted"; unified the primary/sub-agent and dependency classification terminology; corrected the 3.2 table reference and the 2.8 review gate annotation.
- AGENTS alignment: the lifecycle wording distinguishes implementation, commit, and release; the skill structure contract added the "core rules" section whitelist and the Qoder CLI 1.1.99 `rules` limitation; clarified that development entries are generated by script copying.
- Lifecycle main-chain review: per independent review, unified the R1 review wording (G4 non-author), the R2 approver and security-exception decider (human approver), the escalation target (initiator or portfolio committee), the G7 failure action and gate record fields; completed the portfolio project-layer decision set and gave a default value for the work-in-progress limit; fixed the skill title sequence whitelist as a contract test.

### Fixed (1.1.2)

- Fixed the `@snowcore8/se-mcp` standalone release package missing `rules/` and `skills/` resources: added the `scripts/materialize.sh mcp` assembly target, and the release workflow now publishes the assembled directory; `scripts/check.sh` validates the in-package resources and runs a load smoke test.
- Document corrections: the Qoder CN MCP configuration path is `~/.qoder-cn/settings.json`, the international CLI command, and the Defer decision explanation; the README hooks description matches the actual injection behavior after 1.1.0.

## [1.1.1] - 2026-11-30

### Changed (1.1.1)

- `scripts/bump-version.mjs` and `scripts/check.sh` sync validation of the `mcp/package.json` and `package-lock.json` workspace versions.

### Fixed (1.1.1)

- Fixed the release manifest not including `mcp/package.json`: the 1.1.0 release workflow failed by republishing the old version 1.0.0 in the MCP step.

## [1.1.0] - 2026-11-30

### Changed (1.1.0)

- The Qoder plugin manifest declares `"rules": "./rules/"`; Qoder IDE loads the governance charter as the Rules component, and `SessionStart` no longer injects the full text.
- The three-end charter entries split per host resolution capability: the Qoder rules and Qwen project entries are prepended with the platform front matter; Qwen `constraints/` and DSH `rules/` use the headerless body.
- Qoder CLI 1.1.99 ignores the `rules` manifest field; that version only has the reminder and time, without the full charter text; the CLI must be upgraded or the IDE used.

### Removed (1.1.0)

- The Qoder hook removed the full-text injection, sha256 deduplication, and the 64 KiB check, keeping only the reminder, time, and post-compaction reminder; deleted `shared/scripts/lib/qoder.js` and `shared/scripts/lib/paths.js`.

## [1.0.0] - 2026-11-28

### Added (1.0.0)

- Added the MCP server `@snowcore8/se-mcp`: 8 tools (clause review, risk grading, gate record, skill index, stage suggestion, change assessment, release checklist, retrospective template).

### Changed (1.0.0)

- A whole new generation: se-governance (software engineering governance suite) replaces the old-generation global-user-constraints.
- The governance charter was rewritten: an 8-stage full lifecycle (S0 intake–S7 wrap-up, gates G0–G7); rule numbering changed to the domain-prefix system (SEC/AUT/IRR/HON/INT/GAT/EXE/CHG/UNC/OUT).
- The skill system was rebuilt: 24 skills (8 lifecycle main-chain, 13 coding dimensions, 3 agent engineering), each with stage responsibilities, gate evidence, and a dimension index.
- The hooks, scripts, and workflows were all rewritten: the Markdown validator moved to `scripts/mdcheck`; the packaging artifact was renamed `se-governance-<package>-<version>.zip`; the npm package names changed to `@snowcore8/se-{dsh,qoder,qwen,mcp}`.
- The body and references of the 24 skills completed a sentence-by-sentence semantic review: cross-skill duplicate rules now point to the single jurisdiction party, vague wording was all made decidable, and gate decisions align with the charter's six decision types; the skill description is capped at 1KB counted in UTF-8 bytes and fixed as a contract test.

### Deprecated (1.0.0)

- The old-generation packages `@snowcore8/{qoder,qwen,dsh}-global-user-constraints` are deprecated; they remain on npm but are no longer updated.

### Fixed (1.0.0)

- The `constraints-check` command completed its frontmatter, fixing the Qoder plugin validation warning.
