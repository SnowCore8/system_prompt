# Global Agent Behavior Constraints (DSH bundle)

Provides DSH sessions with the global agent behavior constraints, 17 skills, and a completion discipline reminder on every user message. The constraints enter every model request as a system-prompt section; the reminder is wrapped in `<system-reminder>`, issues no extra model request, and stores no credentials or accesses the network.

## Prerequisites

- Use a DSH environment that supports bundles and skill providers.
- Install through pnpm or a local directory; after installation, enable the bundle on the Plugins page.

## First-time enablement

1. Install the bundle with the command below.
2. Find `@snowcore8/global-agent-behavior-constraints-dsh` on the **Plugins** page and enable it, or use `plugin_manager install_bundle`.
3. Open a new session and confirm the constraints section, the 17 skills, and the user-message reminder all appear; after disabling the bundle, new sessions are no longer injected.

## Components

- Global behavior constraints: injects the packaged `rules/global-agent-behavior-constraints.md` through `systemPrompt.section()`. If the user-level `AGENTS.md`, after normalization (strip the BOM, unify line endings, trim surrounding whitespace), has identical content, injection is skipped to avoid duplication.
- Skills: register the index of the 17 skills through a skill provider and read `SKILL.md` on demand.
- Reminder: listens for `agent/inbox/inserted` and injects a fixed reminder once per message with `source.kind = user`; the text is wrapped in `<system-reminder>` and declares `source.form = instructions`.
- Display resources: `locale/en.json` and `locale/zh.json` provide the title, description, and detail path; `icon.svg` is exported through `package.json`'s `exports`, and `docs/DETAIL*.md` and `docs/preview.svg` are published through `files`.

## Install

```bash
pnpm dsh plugin --profile web add @snowcore8/global-agent-behavior-constraints-dsh@<version>
```

Install from a local directory:

```bash
pnpm dsh plugin --profile web add ./global-agent-behavior-constraints-dsh
```

Or use:

```text
plugin_manager install_bundle
  target: "@snowcore8/global-agent-behavior-constraints-dsh@<version>"
```

## Limitations and uninstall

- The bundle has no settings page, issues no network requests, and stores no credentials.
- After disabling or uninstalling the bundle, new sessions are no longer injected with the section, skills, and reminder; content already in context is not withdrawn automatically.
- Time is injected by DSH itself; this bundle does not inject it twice.

## Post-install confirmation

After enabling the bundle on the Plugins page, open a new session and confirm the global behavior constraints section and the user-message reminder are injected; if the user-level `AGENTS.md` already has identical content after normalization, the section is skipped by design.
