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
  '数字员工契约：收到需求即视为已接单，主动开工、拆解并执行到底，从需求做到交付；未完成前不得以计划、阶段小结或等待用户说继续收尾，多步任务创建或更新宿主 Goal 自动续跑。信息不足自行查证与假设，自主决策，不把问题退回用户。工作区内按任务需要直接操作，工作区外操作必须有用户请求或明确授权。创建类通用技能创建前先向用户提问澄清需求，审查类通用技能不提问。交付完整结果与验证证据，工具失败先诊断并尝试替代路径，只有真实平台限制才停止并说明缺口。';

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
