/**
 * 时间格式化：与 DSH `time-context` 同构的三行读数、秒精度时间戳与耗时。
 *
 * 时区依次取 TZ（经 Intl 校验）、Intl 系统时区、/etc/timezone，最后用 UTC 整点偏移兜底。
 */

import { readFileSync } from 'node:fs';

/** @returns {Date} */
export function currentTime() {
  return new Date();
}

/**
 * 解析当前请求应使用的时区名。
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
      // 无效时区会在此抛异常
      formatter.format(now);
      return tz;
    } catch {
      // 无效时区，继续尝试其他方式
    }
  }

  try {
    const resolved = Intl.DateTimeFormat().resolvedOptions().timeZone;
    if (resolved) {
      return resolved;
    }
  } catch {
    // 忽略
  }

  try {
    const etcTimezone = readFileSync('/etc/timezone', 'utf-8').trim();
    if (etcTimezone) {
      return etcTimezone;
    }
  } catch {
    // 忽略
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
 * 把毫秒耗时格式化为 `1d 2h 3m 4s` 形式。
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
 * 创建指定时区的时间戳格式器；时区不可用时退回进程时区。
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
 * 用给定格式器渲染秒精度时间戳，形如 `2026-12-01T10:20:30+08:00[Asia/Shanghai]`。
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
 * 生成带数值偏移与 IANA 时区的秒精度时间戳。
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
 * 浏览器时区策略行；措辞与 DSH `time-context` 一致。
 *
 * @param {{ kind: 'resolved', timeZone: string } | { kind: 'mixed', timeZones: string[] } | { kind: 'missing' }} context
 * @returns {string}
 */
export function renderBrowserTimeZone(context) {
  if (context.kind === 'mixed') {
    return (
      `Browser time zone for this request: mixed ${JSON.stringify(context.timeZones)}. ` +
      'Ask the user to clarify otherwise-unqualified dates and times.'
    );
  }
  if (context.kind === 'missing') {
    return (
      'Browser time zone for this request: unavailable. ' +
      'Ask the user to clarify otherwise-unqualified dates and times.'
    );
  }
  return (
    `Browser time zone for this request: ${context.timeZone}. ` +
    'Interpret otherwise-unqualified dates and times in this zone.'
  );
}

/**
 * 生成与 DSH `time-context` 同构的三行读数。
 *
 * 第一行带 turn 与 step；耗时基线在 step 1 取上一条模型可见消息，其余 step 取上一次读数。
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
