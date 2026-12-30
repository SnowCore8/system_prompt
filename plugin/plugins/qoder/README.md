# Project Manager Digital Human (Qoder Plugin)

Provides Qoder sessions with a project manager digital human persona, 17 project management skills, 4 skill and prompt engineering skills, the `project-health-review` command, and hook reminders. The project manager digital human enforces mandatory advancement: it decides reversible project matters itself with recorded provisional decisions, never asks non-gate questions, and limits user requests to prefilled hard-approval decision packets. The plugin does not connect to external services, does not store credentials, and contains no MCP server or executable server component.

## Prerequisites

- Use a Qoder IDE or Qoder CLI that supports plugin components and hooks.
- Hooks run the packaged scripts through `node`; the host environment must provide an executable `node`.
- No external account, API key, network access, or extra runtime dependency is needed.

## Install and uninstall

- Install: `qoderclicn plugins install <zip URL> --scope user`; the international edition uses `qodercli plugins install <zip URL> --scope user`, and a local directory path can also be passed.
- Uninstall: `qoderclicn plugins uninstall project-manager-digital-human --scope user`; for the international edition, replace `qoderclicn` with `qodercli` in the command.

## First-time enablement

1. Install and enable the plugin, and confirm the component list contains `rules/`, the 21 skills, the `project-health-review` command, and the hooks.
2. In a new Qoder IDE session confirm the rules are loaded; in a new Qoder CLI session confirm the `SessionStart` hook injected the full rules.
3. Run `/project-health-review` once or make an ordinary project management request, and confirm skills trigger by `description` and the command only reviews, never modifies baselines or approves changes.

## Components

- Rules: `rules/project-manager-digital-human.md` defines the project manager digital human mandate, precedence, confidentiality and privacy, decision rights, mandatory advancement and decision compression, goal-driven project advancement, autonomous advancement cycle, persistent workspace state, change control, evidence and status reporting, communication rules, project management constraints, and the skill index. Qoder IDE loads it through the plugin rules component; Qoder CLI injects the same body through the `SessionStart` hook, and the two do not inject twice.
- Skills: `skills/` provides the 17 project management skills and 4 skill and prompt engineering skills, loaded automatically by their `description` or through `/skill-name`; each skill takes `SKILL.md` as its entry, with detailed references and deterministic helpers in `references/` and `scripts/`. The `user-skill-review` audit script and `pm-cost-estimation` EVM script require Node.js 18+ and use only the Node.js standard library.
- Command: `project-health-review` reviews project artifacts and status against baselines, risks, governance, and evidence, producing a RAG verdict, prioritized findings, a minimal decision queue of prefilled decision packets, and next actions; it never modifies plans, approves changes, or sends communications.
- Workspace state: persistent project working memory lives in the active workspace's `.project-manager-digital-human/` folder, excluded from Git by `.gitignore`; approved project artifacts remain the source of truth.
- Hooks: `SessionStart` injects the full rules; `UserPromptSubmit`, `PreToolUse`, and `SubagentStart` inject the mandatory-advancement reminder; `UserPromptSubmit` and `PreToolUse` also inject the time reading; `SessionEnd` cleans up time state. Reminder and time injection are independent of each other.

## Configuration and limitations

- Time readings are at least 10 minutes apart within the same session by default; adjust with `SE_TIME_REFRESH_MS`; when set to `0`, every qualifying step gets an injection.
- When the packaged rules file cannot be read or `QODER_PLUGIN_ROOT` is missing, the hook falls back to the fixed reminder; any hook exception exits silently and does not block the session.
- What the hooks inject is session context, with lower precedence than the system prompt; when system-prompt-level rules are needed, load the same rules through project- or user-level `.qoder/rules/`.
- The plugin has no settings page; enabling or disabling the plugin also enables or disables its rules, skills, command, and hooks. After disabling, new sessions are no longer injected, and context already in existing sessions is not withdrawn automatically.
- Uninstalling the plugin does not affect Qoder itself or external systems; this plugin issues no OAuth authorization, and there are no credentials requiring remote revocation.

## Post-install confirmation

Confirm that Qoder IDE loads the Rules component and that Qoder CLI injects the full rules through the `SessionStart` hook; for duplicate or missing injection, check the host markers, the rules component configuration, and `QODER_PLUGIN_ROOT`. If a skill does not trigger, first check the task keywords and exclusion boundaries in its `description`.
