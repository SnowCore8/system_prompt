# Global Agent Behavior Constraints (Qoder Plugin)

Provides Qoder sessions with a standing set of behavior constraints, 17 skills, the `constraints-check` review command, and hook reminders. The plugin does not connect to external services, does not store credentials, and contains no MCP server or executable server component.

## Prerequisites

- Use a Qoder IDE or Qoder CLI that supports plugin components and hooks.
- Hooks run the packaged scripts through `node`; the host environment must provide an executable `node`.
- No external account, API key, network access, or extra runtime dependency is needed.

## Install and uninstall

- Install: `qoderclicn plugins install <zip URL> --scope user`; the international edition uses `qodercli plugins install <zip URL> --scope user`, and a local directory path can also be passed.
- Uninstall: `qoderclicn plugins uninstall global-agent-behavior-constraints --scope user`; for the international edition, replace `qoderclicn` with `qodercli` in the command.

## First-time enablement

1. Install and enable the plugin, and confirm the component list contains `rules/`, the 17 skills, the `constraints-check` command, and the hooks.
2. In a new Qoder IDE session confirm the rules are loaded; in a new Qoder CLI session confirm the `SessionStart` hook injected the full constraints.
3. Run `/constraints-check` once or make an ordinary coding request, and confirm skills trigger by `description` and the command only reviews, never executes.

## Components

- Rules: `rules/global-agent-behavior-constraints.md` specifies the confidentiality, authorization, irreversibility, honesty, and intent red lines, plus expression rules, general coding constraints, and the skill index. Qoder IDE loads it through the plugin rules component; Qoder CLI injects the same body through the `SessionStart` hook, and the two do not inject twice.
- Skills: `skills/` provides the 17 skills, loaded automatically by their `description` or through `/skill-name`; each skill takes `SKILL.md` as its entry, with detailed rules and resources in `references/`, `scripts/`, and `assets/`.
- Command: `constraints-check` reviews the current request, plan, or command pending execution and outputs the conclusion, the rules hit, evidence gaps, and compliant remediation; it never executes the object under review.
- Hooks: `SessionStart` injects the full constraints; `UserPromptSubmit`, `PreToolUse`, and `SubagentStart` inject the completion discipline reminder; `UserPromptSubmit` and `PreToolUse` also inject the time reading; `SessionEnd` cleans up time state. Reminder and time injection are independent of each other.

## Configuration and limitations

- Time readings are at least 10 minutes apart within the same session by default; adjust with `SE_TIME_REFRESH_MS`; when set to `0`, every qualifying step gets an injection.
- When the packaged rules file cannot be read or `QODER_PLUGIN_ROOT` is missing, the hook falls back to the fixed reminder; any hook exception exits silently and does not block the session.
- What the hooks inject is session context, with lower precedence than the system prompt; when system-prompt-level rules are needed, load the same rules through project- or user-level `.qoder/rules/`.
- The plugin has no settings page; enabling or disabling the plugin also enables or disables its rules, skills, command, and hooks. After disabling, new sessions are no longer injected, and context already in existing sessions is not withdrawn automatically.
- Uninstalling the plugin does not affect Qoder itself or external systems; this plugin issues no OAuth authorization, and there are no credentials requiring remote revocation.

## Post-install confirmation

Confirm that Qoder IDE loads the Rules component and that Qoder CLI injects the full constraints through the `SessionStart` hook; for duplicate or missing injection, check the host markers, the rules component configuration, and `QODER_PLUGIN_ROOT`. If a skill does not trigger, first check the task keywords and exclusion boundaries in its `description`.
