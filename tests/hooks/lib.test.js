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

/** Compute the sha256 digest used by tests. */
function sha256(data) {
  return createHash('sha256').update(data).digest('hex');
}

/**
 * Create a temporary directory for tests and clean it up after the test ends.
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
  it('combines d/h/m/s with seconds always present', () => {
    assert.equal(formatDuration(0), '0s');
    assert.equal(formatDuration(1000), '1s');
    assert.equal(formatDuration(65_000), '1m 5s');
    assert.equal(formatDuration(3_661_000), '1h 1m 1s');
    assert.equal(formatDuration(90_061_000), '1d 1h 1m 1s');
    assert.equal(formatDuration(-5000), '0s');
  });
});

describe('time text formatting', () => {
  const now = new Date(2026, 0, 2, 3, 4, 5);
  const stamp = formatTimestamp(now);

  it('formatTimestamp is second-precision with numeric offset and zone name', () => {
    assert.match(stamp, /^2026-01-02T03:04:05[+-]\d{2}:\d{2}\[.+\]$/);
    assert.ok(stamp.endsWith(`[${timezoneName(now) || 'UTC'}]`));
  });

  it('renderBrowserTimeZone matches the DSH wording for all three strategies', () => {
    assert.equal(
      renderBrowserTimeZone({ kind: 'resolved', timeZone: 'Asia/Shanghai' }),
      'Browser time zone for this request: Asia/Shanghai. ' +
        'Interpret otherwise-unqualified dates and times in this zone.',
    );
    assert.equal(
      renderBrowserTimeZone({ kind: 'mixed', timeZones: ['UTC', 'Asia/Shanghai'] }),
      'Browser time zone for this request: mixed ["UTC","Asia/Shanghai"]. ' +
        'Interpret otherwise-unqualified dates and times using the request context.',
    );
    assert.equal(
      renderBrowserTimeZone({ kind: 'missing' }),
      'Browser time zone for this request: unavailable. ' +
        'Interpret otherwise-unqualified dates and times using the request context.',
    );
  });

  it('formatClockText has three lines; the step 1 baseline is the model-visible message', () => {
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

  it("formatClockText uses this turn's previous reading as the baseline for later steps", () => {
    const text = formatClockText({ now, turn: 3, step: 2, previous: now.getTime() - 1000 });
    assert.match(text, /^Time sampled while preparing turn 3, step 2: /m);
    assert.match(text, /Elapsed since the preceding step context: 1s\.$/);
  });

  it('formatClockText reports unavailable when there is no baseline', () => {
    const text = formatClockText({ now, turn: 1, step: 1, previous: null });
    assert.match(text, /Elapsed since the preceding model-visible message: unavailable\.$/);
  });

  it('an invalid TZ falls back to the system zone', () => {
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

  it('false when there is no entry argument', () => {
    process.argv[1] = '';
    try {
      assert.equal(isMain(import.meta.url), false);
    } finally {
      process.argv[1] = original;
    }
  });

  it('false for an invalid metaUrl', () => {
    process.argv[1] = fileURLToPath(import.meta.url);
    try {
      assert.equal(isMain('not a url'), false);
    } finally {
      process.argv[1] = original;
    }
  });

  it('true when the entry equals the current module', () => {
    process.argv[1] = fileURLToPath(import.meta.url);
    try {
      assert.equal(isMain(import.meta.url), true);
    } finally {
      process.argv[1] = original;
    }
  });

  it('still recognized as the entry when invoked through a symlink path', (t) => {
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
  it('returns null when dataDir or sessionId is missing', (t) => {
    const dir = tempDir(t);
    assert.equal(createClockState({ dataDir: undefined, sessionId: 's1' }), null);
    assert.equal(createClockState({ dataDir: dir, sessionId: '' }), null);
    assert.equal(createClockState({ dataDir: dir, sessionId: 42 }), null);
  });

  it('computes the path per session and supports writing, reading, and clearing', (t) => {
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

  it('invalid state content is treated as no state', (t) => {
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

  it('degrades silently when writing fails', (t) => {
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

  it('clearing nonexistent state is silent', (t) => {
    const dir = tempDir(t);
    const state = createClockState({ dataDir: dir, sessionId: 'session-clear' });
    assert.ok(state);
    assert.doesNotThrow(() => state.clear());
  });
});
