/**
 * 时间 hook 的会话状态：按 session 记录 turn、step 与两次读数时间。
 *
 * `lastInjection` 服务节流，`lastTurnInjection` 是本轮 step 2 起的耗时基线。
 * 状态文件位于宿主提供的插件数据目录；没有数据目录或 session_id 时返回 null，
 * 调用方据此退化为无状态模式。读写失败一律吞掉。
 */

import { createHash } from 'node:crypto';
import { mkdirSync, readFileSync, renameSync, unlinkSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';

/** 计算 session 标识的 sha256 十六进制摘要。 */
function sha256(data) {
  return createHash('sha256').update(data).digest('hex');
}

/**
 * 把可选时间字段归一为毫秒时间戳或 null。
 *
 * @param {unknown} value
 * @returns {number | null}
 */
function optionalTime(value) {
  return typeof value === 'number' && Number.isFinite(value) ? value : null;
}

/**
 * 创建会话状态句柄。
 *
 * @param {{ dataDir?: string, sessionId?: unknown, namespace?: string }} options
 * @returns {{
 *   path: string,
 *   load: () => ({
 *     turn: number,
 *     step: number,
 *     lastInjection: number | null,
 *     lastTurnInjection: number | null,
 *   } | null),
 *   save: (state: {
 *     turn: number,
 *     step: number,
 *     lastInjection: number | null,
 *     lastTurnInjection: number | null,
 *   }) => void,
 *   clear: () => void,
 * } | null}
 */
export function createClockState({ dataDir, sessionId, namespace = 'clock' }) {
  if (!dataDir || typeof sessionId !== 'string' || !sessionId) {
    return null;
  }

  const digest = sha256(sessionId).slice(0, 32);
  const path = join(dataDir, namespace, `${digest}.json`);

  return {
    path,

    load() {
      try {
        const data = JSON.parse(readFileSync(path, 'utf-8'));
        const turn = data.turn;
        const step = data.step;
        if (!Number.isSafeInteger(turn) || turn < 0) {
          return null;
        }
        if (!Number.isSafeInteger(step) || step < 0) {
          return null;
        }
        return {
          turn,
          step,
          lastInjection: optionalTime(data.lastInjection),
          lastTurnInjection: optionalTime(data.lastTurnInjection),
        };
      } catch {
        return null;
      }
    },

    save(state) {
      const temp = `${path}.${process.pid}.${Math.random().toString(36).slice(2)}.tmp`;
      try {
        mkdirSync(dirname(path), { recursive: true });
        writeFileSync(
          temp,
          JSON.stringify({
            turn: state.turn,
            step: state.step,
            lastInjection: state.lastInjection,
            lastTurnInjection: state.lastTurnInjection,
          }),
          { encoding: 'utf-8', mode: 0o600 },
        );
        renameSync(temp, path);
      } catch {
        // 忽略：无法写状态时退化为无状态
        try {
          unlinkSync(temp);
        } catch {
          // 临时文件可能尚未创建
        }
      }
    },

    clear() {
      try {
        unlinkSync(path);
      } catch {
        // 忽略：状态本来就不存在
      }
    },
  };
}
