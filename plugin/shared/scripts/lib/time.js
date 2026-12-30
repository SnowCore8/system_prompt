/**
 * Time formatting: the three-line reading isomorphic to DSH `time-context`, a second-precision timestamp, and elapsed time.
 *
 * The time zone is taken in order from TZ (validated via Intl), the Intl system time zone, /etc/timezone, and finally a whole-hour UTC offset as fallback.
 */

import { readFileSync } from 'node:fs';

/** @returns {Date} */
export function currentTime() {
  return new Date();
}

/**
 * Parse the time zone name to use for the current request.
 *
 * @param {Date} now
 * @returns {string}
 */
export function timezoneName(now) {
  const tz = (process.env.TZ || '').trim().replace(/^:/, '');
  if (tz) {
    try {
      const formatter = new Intl.DateTimeFormat('en-US', {
        timeZone: tz,
        timeZoneName: 'longOffset',
      });
      // An invalid time zone throws here
      formatter.format(now);
      return tz;
    } catch {
      // Invalid time zone; keep trying other sources
    }
  }

  try {
    const resolved = Intl.DateTimeFormat().resolvedOptions().timeZone;
    if (resolved) {
      return resolved;
    }
  } catch {
    // Ignore
  }

  try {
    const etcTimezone = readFileSync('/etc/timezone', 'utf-8').trim();
    if (etcTimezone) {
      return etcTimezone;
    }
  } catch {
    // Ignore
  }

  const offset = -now.getTimezoneOffset();
  if (offset === 0) {
    return 'UTC';
  }
  const sign = offset >= 0 ? '+' : '-';
  const absHours = Math.floor(Math.abs(offset) / 60);
  return `UTC${sign}${absHours}`;
}

/**
 * Format a millisecond elapsed time as `1d 2h 3m 4s`.
 *
 * @param {number} elapsedMs
 * @returns {string}
 */
export function formatDuration(elapsedMs) {
  const totalSeconds = Math.max(0, Math.floor(elapsedMs / 1000));
  const days = Math.floor(totalSeconds / 86400);
  const hours = Math.floor((totalSeconds % 86400) / 3600);
  const minutes = Math.floor((totalSeconds % 3600) / 60);
  const seconds = totalSeconds % 60;

  const parts = [];
  if (days > 0) {
    parts.push(`${days}d`);
  }
  if (hours > 0) {
    parts.push(`${hours}h`);
  }
  if (minutes > 0) {
    parts.push(`${minutes}m`);
  }
  parts.push(`${seconds}s`);
  return parts.join(' ');
}

/**
 * Create a timestamp formatter for the given time zone; fall back to the process time zone when the zone is unavailable.
 *
 * @param {string} zone
 * @returns {Intl.DateTimeFormat}
 */
function timestampFormatter(zone) {
  const base = {
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
    hour: '2-digit',
    minute: '2-digit',
    second: '2-digit',
    hourCycle: 'h23',
    timeZoneName: 'longOffset',
  };
  try {
    return new Intl.DateTimeFormat('en-US', { ...base, timeZone: zone });
  } catch {
    return new Intl.DateTimeFormat('en-US', base);
  }
}

/**
 * Render a second-precision timestamp with the given formatter, shaped like `2026-12-01T10:20:30+08:00[Asia/Shanghai]`.
 *
 * @param {Date} now
 * @param {Intl.DateTimeFormat} formatter
 * @param {string} zone
 * @returns {string}
 */
function formatTimestampWith(now, formatter, zone) {
  const parts = Object.fromEntries(formatter.formatToParts(now).map((part) => [part.type, part.value]));
  const offset = String(parts.timeZoneName ?? 'GMT')
    .replace(/^GMT$/, 'GMT+00:00')
    .slice(3);
  return `${parts.year}-${parts.month}-${parts.day}T${parts.hour}:${parts.minute}:${parts.second}${offset}[${zone}]`;
}

/**
 * Generate a second-precision timestamp with a numeric offset and IANA time zone.
 *
 * @param {Date} now
 * @returns {string}
 */
export function formatTimestamp(now) {
  const formatter = timestampFormatter(timezoneName(now));
  const zone = formatter.resolvedOptions().timeZone || timezoneName(now) || 'UTC';
  return formatTimestampWith(now, formatter, zone);
}

/**
 * Browser time zone policy line; wording matches DSH `time-context`.
 *
 * @param {{ kind: 'resolved', timeZone: string } | { kind: 'mixed', timeZones: string[] } | { kind: 'missing' }} context
 * @returns {string}
 */
export function renderBrowserTimeZone(context) {
  if (context.kind === 'mixed') {
    return (
      `Browser time zone for this request: mixed ${JSON.stringify(context.timeZones)}. ` +
      'Interpret otherwise-unqualified dates and times using the request context.'
    );
  }
  if (context.kind === 'missing') {
    return (
      'Browser time zone for this request: unavailable. ' +
      'Interpret otherwise-unqualified dates and times using the request context.'
    );
  }
  return (
    `Browser time zone for this request: ${context.timeZone}. ` +
    'Interpret otherwise-unqualified dates and times in this zone.'
  );
}

/**
 * Generate the three-line reading isomorphic to DSH `time-context`.
 *
 * The first line carries turn and step; the elapsed baseline takes the preceding model-visible message at step 1, and the previous reading at other steps.
 *
 * @param {{ now: Date, turn: number, step: number, previous: number | null }} options
 * @returns {string}
 */
export function formatClockText({ now, turn, step, previous }) {
  const formatter = timestampFormatter(timezoneName(now));
  const zone = formatter.resolvedOptions().timeZone || timezoneName(now) || 'UTC';
  const stamp = formatTimestampWith(now, formatter, zone);
  const elapsed = typeof previous === 'number' ? formatDuration(now.getTime() - previous) : 'unavailable';
  const baseline = step === 1 ? 'model-visible message' : 'step context';

  return [
    `Time sampled while preparing turn ${turn}, step ${step}: ${stamp}`,
    renderBrowserTimeZone({ kind: 'resolved', timeZone: zone }),
    `Elapsed since the preceding ${baseline}: ${elapsed}.`,
  ].join('\n');
}
