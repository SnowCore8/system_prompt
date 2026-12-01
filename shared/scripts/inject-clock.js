#!/usr/bin/env node
/**
 * 时间 hook：按 DSH `time-context` 的读数与调度注入本机时间。
 *
 * 读数只在模型调用前的两个位置出现：用户提交（新一轮的 step 1）与每次工具调用前（下一步）。
 * 文本与 DSH 一致，三行分别是带数字偏移与 IANA 时区的时间戳、时区策略、距基线的耗时；
 * 同一会话两次读数默认至少相隔 10 分钟，`SE_TIME_REFRESH_MS` 可覆盖，设为 0 时每次合格步骤都注入。
 *
 * Qoder 用 `QODER_PLUGIN_DATA` 按 session 记录 turn、step 与两次读数时间；Qwen 不提供插件数据目录，
 * 退化为无状态：turn 1、step 1、耗时为 unavailable。SessionEnd 清理状态。任何异常静默退出 0。
 */

import { emitContext, isMain, runHook } from './lib/hook.js';
import { createClockState } from './lib/state.js';
import { currentTime, formatClockText } from './lib/time.js';

const EVENTS = new Set(['UserPromptSubmit', 'PreToolUse', 'SessionEnd']);

/** DSH `time-context` 的默认注入间隔。 */
const DEFAULT_REFRESH_MS = 600_000;

/**
 * 读取注入间隔；非法值退回默认值，0 表示不节流。
 *
 * @returns {number}
 */
function refreshIntervalMs() {
  const raw = (process.env.SE_TIME_REFRESH_MS ?? '').trim();
  if (!/^\d+$/.test(raw)) {
    return DEFAULT_REFRESH_MS;
  }
  const value = Number(raw);
  return Number.isSafeInteger(value) ? value : DEFAULT_REFRESH_MS;
}

/**
 * 判断本次读数是否落在节流窗口内；挂钟时间倒退时不抑制。
 *
 * @param {number} now
 * @param {number | null} lastInjection
 * @param {number} intervalMs
 * @returns {boolean}
 */
function throttled(now, lastInjection, intervalMs) {
  return intervalMs > 0 && lastInjection !== null && now >= lastInjection && now - lastInjection < intervalMs;
}

/**
 * 创建当前 payload 对应的时钟状态。
 * 没有 QODER_PLUGIN_DATA 或 session_id 时返回 null，即无状态模式。
 *
 * @param {Record<string, unknown>} payload
 */
function stateFor(payload) {
  return createClockState({
    dataDir: process.env.QODER_PLUGIN_DATA,
    sessionId: payload.session_id,
    namespace: 'clock',
  });
}

/**
 * 处理一次时间注入 hook 调用。
 *
 * @param {Record<string, unknown>} payload
 */
async function handle(payload) {
  const event = payload.hook_event_name;
  if (!EVENTS.has(event)) {
    return;
  }

  const state = stateFor(payload);
  if (event === 'SessionEnd') {
    state?.clear();
    return;
  }

  const now = currentTime();
  const stamp = now.getTime();
  const known = state?.load() ?? null;
  const opened = event === 'UserPromptSubmit';
  const turn = opened ? (known?.turn ?? 0) + 1 : (known?.turn ?? 1);
  const step = opened ? 1 : (known?.step ?? 0) + 1;
  const lastInjection = known?.lastInjection ?? null;
  const lastTurnInjection = opened ? null : (known?.lastTurnInjection ?? null);

  if (throttled(stamp, lastInjection, refreshIntervalMs())) {
    state?.save({ turn, step, lastInjection, lastTurnInjection });
    return;
  }

  // step 1 的基线是本轮用户消息（刚提交，即当前时刻）；后续 step 取本轮上一次读数。
  // 无状态宿主没有可知的用户消息时间，报告 unavailable。
  const previous = step === 1 ? (state === null ? null : stamp) : lastTurnInjection;
  state?.save({ turn, step, lastInjection: stamp, lastTurnInjection: stamp });
  emitContext(event, formatClockText({ now, turn, step, previous }));
}

if (isMain(import.meta.url)) {
  await runHook(handle);
}
