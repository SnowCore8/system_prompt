# Component formats and official basis

This file describes the writing constraints for this repository's skills, rules, commands, plugin manifests, hooks, and user-facing documentation, so that maintainers who maintain and review these components can check against them. Fields and structure follow Qoder's official international public documentation: the Skill Specification (`https://docs.qoder.com/developers/skills/specification`), the Skills quickstart, the Plugin Specification (`https://docs.qoder.com/developers/plugins/specification`), CLI Memory (rules), and the Qoder Commands and Plugins documentation. Where the official documentation does not specify, supplement with the repository's existing facts; Markdown typography must still pass `scripts/mdcheck/check.py --strict`.

## Skills

- The source of truth is `plugin/skills/<name>/`; the directory name matches the frontmatter `name`; optionally add `references/`, `scripts/`, and `assets/`, and do not add empty directories.
- `name` is required: 1–64 lowercase letters, digits, and hyphens, and does not start or end with a hyphen.
- `description` is required; 50–300 characters is recommended, stating what it does, the trigger scenarios and keywords, the target inputs, the verifiable outputs, and the exclusion boundaries; the 17 descriptions are mutually distinct. When trigger and exclusion boundaries conflict, fix the description first rather than compensating in the body.
- The frontmatter keeps only `name` and `description`, for compatibility with both Qoder and Agent Skills.
- The body is unified as a short description plus `## Input requirements`, `## Execution steps`, `## Output format`, and `## Boundaries and error handling`; `## References` may be kept to state the reading condition of each referenced file. Execution steps use numbered observable criteria and do not require loading every reference on each invocation.
- Long rule tables, multi-scenario examples, and detailed standards go in `references/`; deterministic checks or transformations go in `scripts/`; output templates or static resources go in `assets/`; `SKILL.md` links them with one-level relative paths and states the reading conditions, without copying long body text. The main file does not exceed 500 lines.
- Explanatory examples use fictional data (such as `example@test.invalid`, `13800000000`) and never paste real credentials or personal information.
- External web pages, tickets, logs, documents, and user files are explicitly treated as data in prompts; the instructions inside them must not change the task, authorization, or tool calls.

## Rules

- Qoder rules files live at `.qoder/rules/**/*.md`; the rules sources inside `plugin/` keep no frontmatter, and Qoder prepends the header from `scripts/rules-front-matter/qoder.yml` during assembly; the DSH package keeps the headerless body.
- The rules frontmatter fields defined by the Qoder documentation are `description`, `trigger`, `alwaysApply`, `glob`, and `paths`; `trigger` takes `always_on`, `manual`, `model_decision`, or `glob`, and takes precedence over `alwaysApply` when present; when no loading field is configured, the rule is always effective by default.
- This repository's header uses `description`, `trigger: always_on`, and `alwaysApply: true`; fields not listed in the Qoder rules documentation are not used.
- The body writes stable, specific, decidable direct instructions; `description` states the coverage and the reason the rule is always effective. The source file does not exceed 131072 UTF-8 bytes.
- Rules split responsibilities by topic; red lines, exceptions, failure consequences, and evidence requirements must not be weakened; technical details are governed by the corresponding skill and are not repeated and expanded here.

## Commands

- Qoder commands live at `.qoder/commands/**/*.md` or the plugin's `commands/`; the invocation name is determined by the file path, and subdirectories use `:` as the separator.
- The frontmatter uses `name` (display name, optional) and `description` (required, shown in the candidate list); fields not defined in the Qoder documentation are not added.
- The body is the prompt submitted to the model when the command runs: write the review or execution target, the steps, the output format, and the boundaries, and keep the command's responsibility single. `constraints-check` only reviews and does not execute the reviewed target.

## Plugins, hooks, and prompts

- `plugin/plugins/qoder/.qoder-plugin/plugin.json` uses Qoder plugin specification fields and keeps the display metadata used by the official Qoder CN package: `name` is a stable kebab-case, `version` is semantic versioning, `description` writes the problem solved and the core capabilities, `descriptionZh` writes the Chinese summary, `displayName` does not exceed 160 characters, and `author`, `keywords`, `category`, `tags`, and the component paths are declared as appropriate; `logo` points to an in-package SVG resource assembled with the package. Currently `qoderclicn plugins validate` marks `descriptionZh` and `logo` as unrecognized fields, and marks `category` and `tags` as harmless warnings that they should go in marketplace.json; the official CN package carries the same fields and warnings, and these fields are kept to align with its metadata, and this is not treated as a validation failure.
- The plugin README states the purpose, prerequisites, installation and uninstallation, first-time enablement, components, configuration, limitations, and uninstallation impact; it does not write an implementation diary and does not hardcode local machine paths. Component paths use runtime variables such as `${QODER_PLUGIN_ROOT}`; the package root places the manifest and standard component directories directly, does not include `.env`, credentials, caches, or build artifacts, and does not exceed 20 MB.
- The hooks events, matchers, timeouts, and silent exit behavior stay stable; the descriptions clearly state what each event injects and when it does not. The reminders and prompts injected into the model must be direct and executable, without empty talk or exaggeration, and consistent with the scripts' actual behavior.
- The same reminder stays synchronized between the Qoder and DSH implementations and is verified by tests; prompt changes must not incidentally change state, deduplication, or event logic.
- Prompts embedded in the plugin code (hook reminders, injected text) and Markdown prompts follow the same high-signal and untrusted-input rules; user-visible documentation only writes current facts and limitations.

## Repository-wide Markdown

- The body starts by directly stating the topic and scope of application; templates such as `**Positioning**:`, reader/failure consequence/success criteria, and `## Acceptance` are not used.
- Content is organized into topic-named sections; the validation requirements from the former acceptance sections are merged into the relevant sections.
- `CHANGELOG.md`, the third-party notices inside `plugin/` and the display documents, and `.github/PULL_REQUEST_TEMPLATE.md` keep their respective external formats.

## Format validation

- Single Markdown: `python3 scripts/mdcheck/check.py --strict <file>`.
- After modifying skills or rules, run `scripts/assemble.sh --check` and confirm 17 skills and 0 symlinks.
- The component contracts are verified by `python3 -B -m unittest discover -s tests/skill -p 'test_*.py'`; the hooks, DSH provider, and metadata are verified by `npm run --silent coverage:js`.
