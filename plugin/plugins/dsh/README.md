# Project Manager Digital Human (DSH bundle)

Provides DSH sessions with the project manager digital human persona rules, 17 project management skills, 4 skill and prompt engineering skills, and a mandatory-advancement reminder on every user message. The persona forces progress by deciding reversible work itself with recorded provisional decisions, never asks non-gate questions, limits user requests to prefilled hard-approval decision packets, and keeps hard approval boundaries; the rules enter every model request as a system-prompt section, the reminder is wrapped in `<system-reminder>`, issues no extra model request, and stores no credentials or accesses the network.

## Prerequisites

- Use a DSH environment that supports bundles and skill providers.
- Install through pnpm or a local directory; after installation, enable the bundle on the Plugins page.

## First-time enablement

1. Install the bundle with the command below.
2. Find `@snowcore8/project-manager-digital-human-dsh` on the **Plugins** page and enable it, or use `plugin_manager install_bundle`.
3. Open a new session and confirm the rules section, the 21 skills, and the user-message reminder all appear; after disabling the bundle, new sessions are no longer injected.

## Components

- Project manager digital human rules: injects the packaged `rules/project-manager-digital-human.md`, including mandatory advancement, decision compression, goal-driven advancement, autonomous advancement cycle, and persistent workspace state rules, through `systemPrompt.section()`. If the user-level `AGENTS.md`, after normalization (strip the BOM, unify line endings, trim surrounding whitespace), has identical content, injection is skipped to avoid duplication.
- Skills: register the index of the 17 project management skills and 4 skill and prompt engineering skills through a skill provider and read `SKILL.md` on demand. The `user-skill-review` audit script and `pm-cost-estimation` EVM script require Node.js 18+ and use only the Node.js standard library.
- Workspace state: persistent project working memory lives in the active workspace's `.project-manager-digital-human/` folder, excluded from Git by `.gitignore`; approved project artifacts remain the source of truth.
- Reminder: listens for `agent/inbox/inserted` and injects a fixed mandatory-advancement reminder once per message with `source.kind = user`; the text is wrapped in `<system-reminder>` and declares `source.form = instructions`.
- Display resources: `locale/en.json` provides the title, description, and detail path; `icon.svg` is exported through `package.json`'s `exports`; `docs/DETAIL.md` provides the user-facing overview with its `docs/preview.svg` illustration and is published through `files`.

## Install

```bash
pnpm dsh plugin --profile web add @snowcore8/project-manager-digital-human-dsh@<version>
```

Install from a local directory:

```bash
pnpm dsh plugin --profile web add ./project-manager-digital-human-dsh
```

Or use:

```text
plugin_manager install_bundle
  target: "@snowcore8/project-manager-digital-human-dsh@<version>"
```

## Limitations and uninstall

- The bundle has no settings page, issues no network requests, and stores no credentials.
- After disabling or uninstalling the bundle, new sessions are no longer injected with the section, skills, and reminder; content already in context is not withdrawn automatically.
- Time is injected by DSH itself; this bundle does not inject it twice.

## Post-install confirmation

After enabling the bundle on the Plugins page, open a new session and confirm the project manager digital human rules section and the user-message reminder are injected; if the user-level `AGENTS.md` already has identical content after normalization, the section is skipped by design.
