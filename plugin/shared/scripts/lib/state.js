/**
 * Session state for the time hook: records turn, step, and the two reading times per session.
 *
 * `lastInjection` serves throttling; `lastTurnInjection` is the elapsed-time baseline from step 2 of the round onward.
 * The state file lives in the plugin data directory provided by the host; when there is no data directory or session_id it returns null,
 * and the caller degrades to stateless mode accordingly. All read/write failures are swallowed.
 */

import { createHash } from 'node:crypto';
import { mkdirSync, readFileSync, renameSync, unlinkSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';

/** Compute the sha256 hex digest of the session identifier. */
function sha256(data) {
  return createHash('sha256').update(data).digest('hex');
}

/**
 * Normalize an optional time field into a millisecond timestamp or null.
 *
 * @param {unknown} value
 * @returns {number | null}
 */
function optionalTime(value) {
  return typeof value === 'number' && Number.isFinite(value) ? value : null;
}

/**
 * Create the session state handle.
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
        // Ignore: degrade to stateless when the state cannot be written
        try {
          unlinkSync(temp);
        } catch {
          // The temp file may not have been created yet
        }
      }
    },

    clear() {
      try {
        unlinkSync(path);
      } catch {
        // Ignore: the state did not exist anyway
      }
    },
  };
}
