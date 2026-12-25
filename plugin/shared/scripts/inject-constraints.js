#!/usr/bin/env node
/**
 * Qoder 约束注入钩子：Qoder CLI 不加载插件 rules 组件，全文改由本脚本在会话启动（含压缩后恢复）时
 * 从包内 rules/global-agent-behavior-constraints.md 读取并注入，且仅当宿主是 Qoder CLI（QODER_CLI/QODERCN_CLI
 * 标记）时注入——桌面版由插件 rules 组件加载，不重复注入；用户提交后（首轮思考前）、每次工具调用前
 * （工具结果返回后的下一次思考前）与子代理启动时输出固定提醒。时间由 inject-clock.js 另行注入。
 *
 * 任何异常静默退出 0，不阻断宿主会话。
 */

import { readFile } from 'node:fs/promises';
import { join } from 'node:path';

import { emitContext, isMain, runHook } from './lib/hook.js';

const REMINDER =
  'Finish every in-scope step you can before replying; stop only at enumerated critical decision points or when context, tool time limits, or platform limits prevent completion, after completing all work that does not depend on the decision, with questions batched once. Never violate **global agent behavior constraints**; red-line violations that are not recognized and corrected fail the task.';

// 宿主在模型思考前触发且支持 additionalContext 的事件。
const EVENTS = new Set(['UserPromptSubmit', 'PreToolUse', 'SubagentStart']);

/**
 * 去掉 front matter，返回正文；无 front matter 时原样返回。
 *
 * @param {string} text
 * @returns {string}
 */
function stripFrontmatter(text) {
  const match = /^---\r?\n[\s\S]*?\r?\n---\r?\n?/.exec(text);
  return match ? text.slice(match[0].length) : text;
}

/**
 * 读取包内全局智能体行为约束全文；插件根缺失、读取失败或正文为空时退回固定提醒。
 *
 * @returns {Promise<string>}
 */
async function constraintsText() {
  const root = process.env.QODER_PLUGIN_ROOT;
  if (!root) {
    return REMINDER;
  }
  try {
    const body = stripFrontmatter(
      await readFile(join(root, 'rules', 'global-agent-behavior-constraints.md'), 'utf-8'),
    ).trim();
    return body === '' ? REMINDER : body;
  } catch {
    return REMINDER;
  }
}

/**
 * 处理一次约束注入 hook 调用。
 *
 * @param {Record<string, unknown>} payload
 */
async function handle(payload) {
  const event = payload.hook_event_name;
  if (event === 'SessionStart') {
    if (process.env.QODER_CLI || process.env.QODERCN_CLI) {
      emitContext('SessionStart', await constraintsText());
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
