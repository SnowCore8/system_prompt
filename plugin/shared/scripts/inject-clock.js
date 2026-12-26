#!/usr/bin/env node
/**
 * Time hook: injects local time following the readings and scheduling of DSH `time-context`.
 *
 * Readings appear only at the two positions before a model call: user submission (step 1 of the new round) and before every tool call (the next step).
 * The text matches DSH; the three lines are, respectively, a timestamp with numeric offset and IANA time zone, the time zone policy, and the elapsed time since the baseline;
 * two readings in the same session are at least 10 minutes apart by default, overridable via `SE_TIME_REFRESH_MS`; when set to 0, every qualifying step gets an injection.
 *
 * Qoder records turn, step, and the two reading times per session using `QODER_PLUGIN_DATA`; when the host provides no plugin data directory,
 * it degrades to stateless: turn 1, step 1, elapsed unavailable. SessionEnd cleans up the state. Any exception exits silently with 0.
 */

import { emitContext, isMain, runHook } from './lib/hook.js';
import { createClockState } from './lib/state.js';
import { currentTime, formatClockText } from './lib/time.js';

const EVENTS = new Set(['UserPromptSubmit', 'PreToolUse', 'SessionEnd']);

/** Default injection interval of DSH `time-context`. */
const DEFAULT_REFRESH_MS = 600_000;

/**
 * Read the injection interval; an invalid value falls back to the default, and 0 means no throttling.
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
 * Decide whether this reading falls inside the throttle window; wall-clock going backwards is not suppressed.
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
 * Create the clock state for the current payload.
 * Returns null when QODER_PLUGIN_DATA or session_id is missing, i.e. stateless mode.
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
 * Handle one time injection hook invocation.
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

  // The baseline of step 1 is this round's user message (just submitted, i.e. now); later steps take the previous reading of this round.
  // A stateless host has no known user-message time; report unavailable.
  const previous = step === 1 ? (state === null ? null : stamp) : lastTurnInjection;
  emitContext(event, formatClockText({ now, turn, step, previous }));
  state?.save({ turn, step, lastInjection: stamp, lastTurnInjection: stamp });
}

if (isMain(import.meta.url)) {
  await runHook(handle);
}
