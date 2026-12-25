import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { existsSync, mkdirSync, mkdtempSync, rmSync, symlinkSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join } from 'node:path';
import { describe, it } from 'node:test';
import { fileURLToPath, pathToFileURL } from 'node:url';

import { isMain } from '../../plugin/shared/scripts/lib/hook.js';
import { createClockState } from '../../plugin/shared/scripts/lib/state.js';
import {
  formatClockText,
  formatDuration,
  formatTimestamp,
  renderBrowserTimeZone,
  timezoneName,
} from '../../plugin/shared/scripts/lib/time.js';

/** 计算测试用 sha256 摘要。 */
function sha256(data) {
  return createHash('sha256').update(data).digest('hex');
}

/**
 * 建一个测试用临时目录，并在测试结束时清理。
 *
 * @param {import('node:test').TestContext} t
 * @returns {string}
 */
function tempDir(t) {
  const dir = mkdtempSync(join(tmpdir(), 'hooks-lib-'));
  t.after(() => rmSync(dir, { recursive: true, force: true }));
  return dir;
}

describe('time.formatDuration', () => {
  it('按 d/h/m/s 组合且秒始终存在', () => {
    assert.equal(formatDuration(0), '0s');
    assert.equal(formatDuration(1000), '1s');
    assert.equal(formatDuration(65_000), '1m 5s');
    assert.equal(formatDuration(3_661_000), '1h 1m 1s');
    assert.equal(formatDuration(90_061_000), '1d 1h 1m 1s');
    assert.equal(formatDuration(-5000), '0s');
  });
});

describe('time 文本格式', () => {
  const now = new Date(2026, 0, 2, 3, 4, 5);
  const stamp = formatTimestamp(now);

  it('formatTimestamp 精确到秒并带数值偏移与时区名', () => {
    assert.match(stamp, /^2026-01-02T03:04:05[+-]\d{2}:\d{2}\[.+\]$/);
    assert.ok(stamp.endsWith(`[${timezoneName(now) || 'UTC'}]`));
  });

  it('renderBrowserTimeZone 三种策略与 DSH 措辞一致', () => {
    assert.equal(
      renderBrowserTimeZone({ kind: 'resolved', timeZone: 'Asia/Shanghai' }),
      'Browser time zone for this request: Asia/Shanghai. ' +
        'Interpret otherwise-unqualified dates and times in this zone.',
    );
    assert.equal(
      renderBrowserTimeZone({ kind: 'mixed', timeZones: ['UTC', 'Asia/Shanghai'] }),
      'Browser time zone for this request: mixed ["UTC","Asia/Shanghai"]. ' +
        'Ask the user to clarify otherwise-unqualified dates and times.',
    );
    assert.equal(
      renderBrowserTimeZone({ kind: 'missing' }),
      'Browser time zone for this request: unavailable. ' +
        'Ask the user to clarify otherwise-unqualified dates and times.',
    );
  });

  it('formatClockText 三行，step 1 的基线是模型可见消息', () => {
    const text = formatClockText({ now, turn: 3, step: 1, previous: now.getTime() - 65_000 });
    const lines = text.split('\n');
    assert.equal(lines.length, 3);
    assert.equal(lines[0], `Time sampled while preparing turn 3, step 1: ${stamp}`);
    assert.match(
      lines[1],
      /^Browser time zone for this request: .+\. Interpret otherwise-unqualified dates and times in this zone\.$/,
    );
    assert.equal(lines[2], 'Elapsed since the preceding model-visible message: 1m 5s.');
  });

  it('formatClockText 后续 step 的基线是本轮上一次读数', () => {
    const text = formatClockText({ now, turn: 3, step: 2, previous: now.getTime() - 1000 });
    assert.match(text, /^Time sampled while preparing turn 3, step 2: /m);
    assert.match(text, /Elapsed since the preceding step context: 1s\.$/);
  });

  it('formatClockText 无基线时报告 unavailable', () => {
    const text = formatClockText({ now, turn: 1, step: 1, previous: null });
    assert.match(text, /Elapsed since the preceding model-visible message: unavailable\.$/);
  });

  it('无效 TZ 回退到系统时区', () => {
    const saved = process.env.TZ;
    process.env.TZ = 'Invalid/Zone';
    try {
      const zone = timezoneName(now);
      assert.notEqual(zone, 'Invalid/Zone');
      assert.ok(new Intl.DateTimeFormat('en-US', { timeZone: zone }).format(now));
    } finally {
      if (saved === undefined) {
        delete process.env.TZ;
      } else {
        process.env.TZ = saved;
      }
    }
  });
});

describe('hook.isMain', () => {
  const original = process.argv[1];

  it('没有入口参数时为 false', () => {
    process.argv[1] = '';
    try {
      assert.equal(isMain(import.meta.url), false);
    } finally {
      process.argv[1] = original;
    }
  });

  it('非法 metaUrl 时为 false', () => {
    process.argv[1] = fileURLToPath(import.meta.url);
    try {
      assert.equal(isMain('not a url'), false);
    } finally {
      process.argv[1] = original;
    }
  });

  it('入口等于当前模块时为 true', () => {
    process.argv[1] = fileURLToPath(import.meta.url);
    try {
      assert.equal(isMain(import.meta.url), true);
    } finally {
      process.argv[1] = original;
    }
  });

  it('经软链路径调用时仍判定为入口', (t) => {
    const dir = mkdtempSync(join(tmpdir(), 'hooks-ismain-'));
    t.after(() => rmSync(dir, { recursive: true, force: true }));
    const real = join(dir, 'entry.js');
    writeFileSync(real, 'export const marker = 1\n', 'utf-8');
    const link = join(dir, 'entry-link.js');
    symlinkSync(real, link);
    process.argv[1] = link;
    try {
      assert.equal(isMain(pathToFileURL(real).href), true);
    } finally {
      process.argv[1] = original;
    }
  });
});

describe('state.createClockState', () => {
  it('无 dataDir 或 sessionId 时返回 null', (t) => {
    const dir = tempDir(t);
    assert.equal(createClockState({ dataDir: undefined, sessionId: 's1' }), null);
    assert.equal(createClockState({ dataDir: dir, sessionId: '' }), null);
    assert.equal(createClockState({ dataDir: dir, sessionId: 42 }), null);
  });

  it('按 session 计算路径并支持写入、读取与清理', (t) => {
    const dir = tempDir(t);
    const state = createClockState({ dataDir: dir, sessionId: 'session-1' });
    assert.ok(state);
    assert.equal(state.path, join(dir, 'clock', `${sha256('session-1').slice(0, 32)}.json`));
    assert.equal(state.load(), null);

    state.save({ turn: 2, step: 3, lastInjection: 1_700_000_000_000, lastTurnInjection: null });
    assert.deepEqual(state.load(), {
      turn: 2,
      step: 3,
      lastInjection: 1_700_000_000_000,
      lastTurnInjection: null,
    });

    state.clear();
    assert.equal(existsSync(state.path), false);
    assert.equal(state.load(), null);
  });

  it('状态内容非法时按无状态处理', (t) => {
    const dir = tempDir(t);
    const state = createClockState({ dataDir: dir, sessionId: 'session-bad' });
    assert.ok(state);
    mkdirSync(dirname(state.path), { recursive: true });

    writeFileSync(state.path, 'not-json', 'utf-8');
    assert.equal(state.load(), null);

    writeFileSync(state.path, JSON.stringify({ lastInjection: 1 }), 'utf-8');
    assert.equal(state.load(), null);

    writeFileSync(state.path, JSON.stringify({ turn: 1, step: 1.5 }), 'utf-8');
    assert.equal(state.load(), null);
  });

  it('写入失败时静默退化', (t) => {
    const dir = tempDir(t);
    const blocker = join(dir, 'not-a-dir');
    writeFileSync(blocker, 'x', 'utf-8');
    const state = createClockState({ dataDir: blocker, sessionId: 'session-save' });
    assert.ok(state);
    assert.doesNotThrow(() =>
      state.save({ turn: 1, step: 1, lastInjection: 1_700_000_000_000, lastTurnInjection: null }),
    );
    assert.equal(state.load(), null);
  });

  it('清理不存在的状态时静默', (t) => {
    const dir = tempDir(t);
    const state = createClockState({ dataDir: dir, sessionId: 'session-clear' });
    assert.ok(state);
    assert.doesNotThrow(() => state.clear());
  });
});
