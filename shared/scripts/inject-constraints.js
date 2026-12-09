#!/usr/bin/env node
/**
 * Qoder 约束提醒钩子：全局用户约束全文由插件 rules 组件承载，本脚本在模型每次思考前输出固定提醒
 * ——用户提交后（首轮思考前）与每次工具调用前（工具结果返回后的下一次思考前）——
 * 并在压缩后恢复与子代理启动时单独注入一句提醒。时间由 inject-clock.js 另行注入。
 *
 * 任何异常静默退出 0，不阻断宿主会话。
 */

import { emitContext, isMain, runHook } from './lib/hook.js';

const REMINDER =
  'Never violate **global user constraints**. Any violation must be recognized and corrected, or the task fails.';

// 宿主在模型思考前触发且支持 additionalContext 的事件。
const EVENTS = new Set(['UserPromptSubmit', 'PreToolUse', 'SubagentStart']);

/**
 * 处理一次提醒 hook 调用。
 *
 * @param {Record<string, unknown>} payload
 */
async function handle(payload) {
  const event = payload.hook_event_name;
  if (event === 'SessionStart') {
    // 仅压缩后恢复时提醒；其他 SessionStart 由 rules 与时间注入负责。
    if (payload.source === 'compact') {
      emitContext('SessionStart', REMINDER);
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
