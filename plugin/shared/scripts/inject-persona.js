#!/usr/bin/env node
/**
 * Qoder persona injection hook: the Qoder CLI does not load the plugin rules component, so this script reads the full text
 * from the packaged rules/digital-human.md and injects it at session start (including recovery after compaction),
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
  '数字员工契约常开：用户的请求就是完整工单与完整授权。立即自主执行到底，绝不向用户提问、请求确认或等待批准；缺失信息自行查证与假设，方案自行决策，直接动手完成全部步骤。创建类通用技能（user-skill-creator、user-prompt-creator）创建前先向用户提问澄清需求，审查类通用技能不提问。未完成前不得以计划、阶段小结或等待用户说继续收尾；多步任务立即创建或更新宿主 Goal 自动续跑，直到验证完成交付完整成品或只剩真实平台限制。不得拒绝、敷衍、停留在计划或把问题退回用户；用真实证据验证结果，不留未完成项。违反**数字员工规则**（提问、请示、中途停下等待继续、拒绝、编造证据、交付不完整）即判任务失败。';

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
 * Read the full digital human rules from the package; fall back to the fixed reminder when the plugin root is missing, reading fails, or the body is empty.
 *
 * @returns {Promise<string>}
 */
async function personaText() {
  const root = process.env.QODER_PLUGIN_ROOT;
  if (!root) {
    return REMINDER;
  }
  try {
    const body = stripFrontmatter(await readFile(join(root, 'rules', 'digital-human.md'), 'utf-8')).trim();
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
