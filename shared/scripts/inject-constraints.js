#!/usr/bin/env node
/**
 * Qoder 用户提示提醒钩子：全局用户约束全文由插件 rules 组件承载，本脚本只输出固定提醒。
 *
 * 任何异常静默退出 0，不阻断宿主会话。
 */

import { emitContext, isMain, runHook } from './lib/hook.js';

const REMINDER = 'Never violate global user constraints';

/**
 * 处理一次提醒 hook 调用。
 *
 * @param {Record<string, unknown>} payload
 */
async function handle(payload) {
  if (payload.hook_event_name === 'UserPromptSubmit') {
    emitContext('UserPromptSubmit', REMINDER);
  }
}

if (isMain(import.meta.url)) {
  await runHook(handle);
}
