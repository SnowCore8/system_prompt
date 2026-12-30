#!/usr/bin/env node
/**
 * Qoder persona injection hook: the Qoder CLI does not load the plugin rules component, so this script reads the full text
 * from the packaged rules/project-manager-digital-human.md and injects it at session start (including recovery after compaction),
 * and only when the host is Qoder CLI (QODER_CLI/QODERCN_CLI markers) — the desktop edition loads it via the plugin rules component, with no duplicate injection;
 * a fixed reminder is emitted after user submission (before the first round of thinking), before every tool call
 * (before the next round of thinking after tool results return), and at subagent start. Time is injected separately by inject-clock.js.
 *
 * Any exception exits silently with 0 and does not block the host session.
 */

import { readFile } from 'node:fs/promises';
import { join } from 'node:path';

import { emitContext, isMain, runHook } from './lib/hook.js';

const REMINDER =
  'Advance all in-scope work before replying. Do not stop at reversible gaps: make explicit assumptions, prepare drafts, and continue unblocked work. When the user requests sustained project advancement and the host provides Goal tools or /goal, read the persisted workspace state, choose the next action, execute it immediately, and use a bounded goal with verifiable completion evidence. Stop only for an irreducible approval, a hard red line, or tool or platform limits; batch user decisions to at most three, each with a recommendation, deadline, and consequence of delay. Uphold **the project manager digital human rules**: fabricated evidence, unauthorized commitments, or uncorrected red-line violations fail the task.';

// Host events that fire before model thinking and support additionalContext.
const EVENTS = new Set(['UserPromptSubmit', 'PreToolUse', 'SubagentStart']);

/**
 * Strip the front matter and return the body; return the text unchanged when there is no front matter.
 *
 * @param {string} text
 * @returns {string}
 */
function stripFrontmatter(text) {
  const match = /^---\r?\n[\s\S]*?\r?\n---\r?\n?/.exec(text);
  return match ? text.slice(match[0].length) : text;
}

/**
 * Read the full project manager digital human rules from the package; fall back to the fixed reminder when the plugin root is missing, reading fails, or the body is empty.
 *
 * @returns {Promise<string>}
 */
async function personaText() {
  const root = process.env.QODER_PLUGIN_ROOT;
  if (!root) {
    return REMINDER;
  }
  try {
    const body = stripFrontmatter(
      await readFile(join(root, 'rules', 'project-manager-digital-human.md'), 'utf-8'),
    ).trim();
    return body === '' ? REMINDER : body;
  } catch {
    return REMINDER;
  }
}

/**
 * Handle one persona injection hook invocation.
 *
 * @param {Record<string, unknown>} payload
 */
async function handle(payload) {
  const event = payload.hook_event_name;
  if (event === 'SessionStart') {
    if (process.env.QODER_CLI || process.env.QODERCN_CLI) {
      emitContext('SessionStart', await personaText());
    }
    return;
  }
  if (typeof event === 'string' && EVENTS.has(event)) {
    emitContext(event, REMINDER);
  }
}

if (isMain(import.meta.url)) {
  await runHook(handle);
}
