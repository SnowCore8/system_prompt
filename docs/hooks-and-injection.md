# Hooks and injection

This file describes the hook events, injection timing, deduplication, and failure semantics on both the Qoder and DSH ends.

This document describes the hook implementation in `plugin/` and the same set of scripts in the Qoder package's `scripts/`; it applies to checking the injection behavior in the Qoder hook list, DSH provider, and documentation inside `plugin/`; the actual behavior is governed by the implementation in `plugin/` and the host configuration.

## Events and injection

| End | Event or mechanism | Injected content |
|---|---|---|
| Qoder | plugin `rules/` (IDE) | The global agent behavior constraints is injected into the system prompt as a Rules component; the manifest declares `"rules": "./rules/"`, and the rules file in the package carries the `trigger: always_on` and `alwaysApply: true` header |
| Qoder | `SessionStart` (CLI only) | The full global agent behavior constraints text, read by `inject-constraints.js` from the package's `rules/global-agent-behavior-constraints.md` with the front matter removed, then injected; injected only when the host carries the `QODER_CLI` or `QODERCN_CLI` marker; the Qoder IDE loads it via the rules component and does not inject it twice |
| Qoder | `UserPromptSubmit` | The `inject-constraints.js` reminder and the three-line time reading from `inject-clock.js`, injected as two separate entries |
| Qoder | `PreToolUse` | The same reminder and the same three-line time reading, injected as two separate entries |
| Qoder | `SubagentStart` | The same reminder, injected into the subagent session; time is not injected |
| Qoder | `SessionEnd` | `inject-clock.js` cleans up the time state for this session |
| DSH | `systemPrompt.section()` | The global agent behavior constraints section; deduplicated by sha256 when identical to the normalized content of the user-level `AGENTS.md` |
| DSH | `agent/inbox/inserted` (`source.kind = user`) | The fixed reminder wrapped in `<system-reminder>` (`source.form = instructions`); injected once per user message, as the user context for the next step |

- Only entries that parse the rules header get the platform front matter prepended, sourced from `scripts/rules-front-matter/qoder.yml`: Qoder's `.qoder/rules` and the package's `rules/` carry `trigger: always_on` and `alwaysApply: true`; `inject-constraints.js` strips the header when reading the package rules; the DSH package's `rules/` is headerless body, injected directly by the section.
- The DSH user-message reminder is wrapped in `<system-reminder>` following the host injection context structure and declares `source.form = instructions`; section injection keeps the headerless original text and adds no extra outer wrapper.
- The two Qoder full-text injection paths are mutually exclusive: the IDE uses the plugin Rules component; the CLI does not load the plugin rules component, and the `SessionStart` hook injects when the host carries `QODER_CLI` or `QODERCN_CLI`.
- The reminder is output by `UserPromptSubmit`, `PreToolUse`, and `SubagentStart`; time is output separately by `inject-clock.js`, and the two do not share text.
- `Stop` does not support `additionalContext`, so it is not used as a reminder injection point.

## Paths and deduplication

- The DSH user-level candidate files are `DSH_HOME/AGENTS.md` and `DSH_AGENTS_HOME/AGENTS.md`; when the environment variables are unset, the defaults are `~/.dsh/AGENTS.md` and `~/.agents/AGENTS.md`.
- DSH deduplication is handled by `canonicalText` in the DSH provider inside `plugin/`: strip the UTF-8 BOM, unify CRLF/CR to LF, trim leading and trailing whitespace, then compute sha256; when the package rules and the candidate file digests match, section injection is skipped. When a candidate file is missing or unreadable, checking continues with the next one.

## Failure semantics

- All hooks fail silently: when the payload is invalid or the event does not match, the exit code is 0 and the host session is not blocked.
- The hook timeout is 10 seconds; no logging, no network access, no spawning subprocesses.
- Check that the event table matches the Qoder hook list, DSH entries, and hook implementation inside `plugin/`, and that the reminder and three-line time text match the hooks test assertions.
- Verify that SessionStart injects the full text only when the CLI marker is present, that the Qoder IDE does not inject it twice, and that compaction recovery triggers SessionStart to re-inject the full text.
- Verify that malformed payloads exit with code 0, the hook timeout is 10 seconds, DSH deduplication ignores BOM/CRLF/leading and trailing whitespace, time throttling defaults to 600000 milliseconds, and injection happens at every step when `SE_TIME_REFRESH_MS=0`.

## Time injection

`inject-clock.js` follows the reading and scheduling implementation of the DSH `time-context` and outputs three lines of text:

- Line 1 `Time sampled while preparing turn <turn>, step <step>: <timestamp>`; the timestamp is second-precision, with a numeric offset and IANA time zone.
- Line 2 `Browser time zone for this request: <zone>.` followed by `Interpret otherwise-unqualified dates and times in this zone.`; `time.js` additionally implements the `mixed` and `missing` context branches for tests and reuse (`missing` outputs the `unavailable` text); the current Qoder hook always passes `resolved`, and DSH does not inject time.
- Line 3 `Elapsed since the preceding model-visible message: <elapsed>` or `... step context: <elapsed>`; step 1 uses this turn's user message (just submitted, i.e., the current moment) as the baseline, and later steps use this turn's previous reading as the baseline; when there is no baseline, it reports `unavailable`.
- The time zone is taken in order from a valid `TZ`, the Intl system time zone, and `/etc/timezone`, finally falling back to the UTC whole-hour offset (see the implementation inside `plugin/`).
- Readings only appear on `UserPromptSubmit` (step 1 of a new turn) and `PreToolUse` (the next step); tool result events do not trigger injection.
- Two readings within the same session are by default at least 600000 milliseconds (10 minutes) apart; `SE_TIME_REFRESH_MS` can override this; when set to `0`, every eligible step injects.
- Qoder uses `QODER_PLUGIN_DATA` to save turn, step, and the two reading times per session; stateless hosts do not throttle.
- The reading body uses the same three-line format as DSH; the `<system-reminder>` outer wrapper is added by the DSH host, and Qoder carries it via `additionalContext`.
