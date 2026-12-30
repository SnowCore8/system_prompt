# Project Manager Digital Human

This suite is for project delivery agents: it provides one project manager digital human rules file, 21 skills (17 project management skills and 4 skill and prompt engineering skills), one project health review command, plus hooks and the two-end plugin packages for Qoder and DSH. The rules govern the project manager mandate, decision rights, mandatory advancement, goal-driven advancement, autonomous advancement cycle, persistent workspace state, change control, evidence and status reporting, confidentiality, authorization, honesty, intent, and communication; the project management skills govern initiation, scope, planning, cost, quality, risk, change, stakeholders, team, procurement, agile delivery, integration, monitoring, governance, benefits, decisions, and closure; the skill and prompt engineering skills govern creating and reviewing skill packages and prompts. The digital human enforces mandatory advancement: it decides reversible project matters itself with recorded provisional decisions, never asks non-gate questions, executes the next unblocked step from workspace state, and limits user requests to prefilled hard-approval decision packets within hard approval boundaries.

Maintainer: SnowCore8.

## Composition

| Component | Content | Carrier |
|---|---|---|
| Project Manager Digital Human Rules | Role and mandate, order of precedence, confidentiality and privacy, authorization and decision rights, mandatory advancement and decision compression, goal-driven advancement, autonomous advancement cycle, persistent workspace state, irreversible commitments and change control, honesty, evidence, and status reporting, intent and scope handling, communication and interaction, project management constraints, and the 21-skill index | The rules file inside `plugin/` (≤128 KiB; Qoder project entries are prepended with a header; Qoder is injected by the plugin rules and the `SessionStart` hook) |
| Skills | 21 skills: 17 project management skills covering initiation, scope, planning, delivery, governance, value, and closure, plus 4 skill and prompt engineering skills | The skill directories inside `plugin/` |
| Command | `project-health-review` reviews project artifacts and status, producing an evidence-based RAG verdict, prioritized findings, a minimal decision queue of prefilled decision packets, and next actions without modifying plans | The commands inside `plugin/` |
| Hooks | Full rules injection, mandatory-advancement reminders, time injection, and state cleanup | The hooks inside `plugin/` |
| Plugin packages | Qoder and DSH two-end manifests, hooks, command, and the DSH provider | The two-end plugins and release manifests inside `plugin/` |

## Skill groups

The project manager digital human rules define the non-skippable decisions, evidence requirements, and red lines; project management practices are governed by the 17 project management skills, and skill and prompt engineering practices are governed by the 4 retained skills.

| Group | Skills |
|---|---|
| Initiation and scope | `pm-project-charter`, `pm-requirements-scope`, `pm-stakeholder-engagement` |
| Planning and integration | `pm-planning-integration`, `pm-schedule-planning`, `pm-cost-estimation`, `pm-quality-assurance`, `pm-team-resource`, `pm-risk-management` |
| Delivery and control | `pm-agile-delivery`, `pm-issue-change-control`, `pm-procurement-vendor`, `pm-monitoring-reporting` |
| Governance and value | `pm-governance-compliance`, `pm-benefits-value`, `pm-decision-analysis` |
| Closure and learning | `pm-closure-lessons` |
| Skill and prompt engineering | `user-skill-creator`, `user-skill-review`, `user-prompt-creator`, `user-prompt-review` |

Each skill's responsibility boundary is in its description and body.

## Installation

| Platform | Method |
|---|---|
| Qoder | Use `qoderclicn` (CN) or `qodercli` (international) to run `plugins install <zip URL> --scope user`, or install by directory after extraction |
| DSH | Use `pnpm dsh plugin --profile web add @snowcore8/project-manager-digital-human-dsh@<version>`; after installation, select the bundle on the **Plugins** page or via `plugin_manager install_bundle` |

Qoder's npm zip direct link (the URL must end with `.zip`):

```bash
qoderclicn plugins install \
  https://cdn.jsdelivr.net/npm/@snowcore8/project-manager-digital-human-qoder@<version>/project-manager-digital-human-qoder-<version>.zip \
  --scope user
```

Qoder's full project manager digital human rules text is injected by the plugin rules component (Qoder IDE, system prompt) and the `SessionStart` hook (Qoder CLI, session context); the two paths are mutually exclusive. Qoder CLI injects the mandatory-advancement reminder and time reading on `UserPromptSubmit` and `PreToolUse`, and the reminder on `SubagentStart`; Qoder IDE loads only via the rules component. When system-prompt-level injection is needed, place `.qoder/rules/project-manager-digital-human.md` from the assembled output (already carrying the `trigger: always_on` and `alwaysApply: true` header) into the project's `.qoder/rules/` or `~/.qoder/rules/`.

After installation, confirm that Qoder IDE has loaded the Rules component and that Qoder CLI has injected the full text via `SessionStart`; for DSH, enable the bundle on the Plugins page and open a new session to confirm the rules section and the user-message reminder are injected.

## License

Documentation and normative text use CC BY 4.0; code and configuration use MIT; license texts are located in the `plugin/` directory.
