# Global Agent Behavior Constraints

This suite is for coding agents: it provides one global agent behavior constraints file, 17 skills, plus hooks and the two-end plugin packages for Qoder and DSH. The global agent behavior constraints govern authorization, confidentiality, irreversibility, honesty, intent, expression, and interaction; the skills govern code, interfaces, data, tests, build artifacts, documentation, and skill engineering.

Maintainer: SnowCore8.

## Composition

| Component | Content | Carrier |
|---|---|---|
| Global Agent Behavior Constraints | The five invariant groups of confidentiality, authorization, irreversibility, honesty, and intent, plus expression and interaction rules, general coding constraints, and the 17-skill index | The rules file inside `plugin/` (≤128 KiB; Qoder project entries are prepended with a header; Qoder is injected by the plugin rules and the `SessionStart` hook) |
| Skills | 17 skills covering code, contracts, quality, security, documentation, and skill engineering | The skill directories inside `plugin/` |
| Hooks | Full constraints injection, reminders, time injection, and state cleanup | The hooks inside `plugin/` |
| Plugin packages | Qoder and DSH two-end manifests, hooks, and the DSH provider | The two-end plugins and release manifests inside `plugin/` |

## Skill groups

The global agent behavior constraints keep only the non-skippable determinations and evidence requirements; coding details and skill engineering are governed by the 17 skills.

| Group | Skills |
|---|---|
| Structure and contracts | `user-architecture-design`, `user-project-structure`, `user-api-data` |
| Code quality | `user-code-style`, `user-naming`, `user-comments`, `user-implementation` |
| Quality attributes | `user-concurrency`, `user-performance`, `user-testing-quality`, `user-debugging` |
| Delivery documentation | `user-documentation` |
| Agent engineering | `user-prompt-creator`, `user-prompt-review`, `user-mcp-engineering` |
| Skill engineering | `user-skill-creator`, `user-skill-review` |

Each skill's responsibility boundary is in its description and body.

## Installation

| Platform | Method |
|---|---|
| Qoder | Use `qoderclicn` (CN) or `qodercli` (international) to run `plugins install <zip URL> --scope user`, or install by directory after extraction |
| DSH | Use `pnpm dsh plugin --profile web add @snowcore8/global-agent-behavior-constraints-dsh@<version>`; after installation, select the bundle on the **Plugins** page or via `plugin_manager install_bundle` |

Qoder's npm zip direct link (the URL must end with `.zip`):

```bash
qoderclicn plugins install \
  https://cdn.jsdelivr.net/npm/@snowcore8/global-agent-behavior-constraints-qoder@<version>/global-agent-behavior-constraints-qoder-<version>.zip \
  --scope user
```

Qoder's full global agent behavior constraints text is injected by the plugin rules component (Qoder IDE, system prompt) and the `SessionStart` hook (Qoder CLI, session context); the two paths are mutually exclusive. Qoder CLI injects the reminder and time reading on `UserPromptSubmit` and `PreToolUse`, and the reminder on `SubagentStart`; Qoder IDE loads only via the rules component. When system-prompt-level injection is needed, place `.qoder/rules/global-agent-behavior-constraints.md` from the assembled output (already carrying the `trigger: always_on` and `alwaysApply: true` header) into the project's `.qoder/rules/` or `~/.qoder/rules/`.

After installation, confirm that Qoder IDE has loaded the Rules component and that Qoder CLI has injected the full text via `SessionStart`; for DSH, enable the bundle on the Plugins page and open a new session to confirm the constraints section and the user message reminder are injected.

## License

Documentation and normative text use CC BY 4.0; code and configuration use MIT; license texts are located in the `plugin/` directory.
