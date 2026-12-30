import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { describe, it } from 'node:test';

import { CLOCK_HOOK, cleanup, contextOf, HOOKS_QODER, makeSandbox, runHook } from './helpers.js';

const STAMP = String.raw`\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}[+-]\d{2}:\d{2}\[.+\]`;

/**
 * Create a plugin data directory and clean it up after the test ends.
 *
 * @param {import('node:test').TestContext} t
 * @returns {string}
 */
function dataDirFor(t) {
  const dir = mkdtempSync(join(tmpdir(), 'hooks-clock-'));
  t.after(() => rmSync(dir, { recursive: true, force: true }));
  return dir;
}

/**
 * Compute the state file path for a session.
 *
 * @param {string} dataDir
 * @param {string} sessionId
 * @returns {string}
 */
function statePath(dataDir, sessionId) {
  const digest = createHash('sha256').update(sessionId).digest('hex').slice(0, 32);
  return join(dataDir, 'clock', `${digest}.json`);
}

/**
 * Read the state file content.
 *
 * @param {string} dataDir
 * @param {string} sessionId
 * @returns {Record<string, unknown>}
 */
function readState(dataDir, sessionId) {
  return JSON.parse(readFileSync(statePath(dataDir, sessionId), 'utf-8'));
}

/**
 * Write the state file directly to simulate session state across windows.
 *
 * @param {string} dataDir
 * @param {string} sessionId
 * @param {Record<string, unknown>} state
 */
function writeState(dataDir, sessionId, state) {
  mkdirSync(join(dataDir, 'clock'), { recursive: true });
  writeFileSync(statePath(dataDir, sessionId), JSON.stringify(state), 'utf-8');
}

describe('inject-clock.js', () => {
  it('a Qoder user submission outputs the three-line reading and records turn/step', async (t) => {
    const box = makeSandbox();
    t.after(() => cleanup(box));
    const dataDir = dataDirFor(t);
    const env = box.env({ QODER_PLUGIN_DATA: dataDir });

    const { code, stdout, stderr } = await runHook(
      CLOCK_HOOK,
      { hook_event_name: 'UserPromptSubmit', session_id: 'session-1' },
      { env },
    );
    assert.equal(code, 0, stderr);

    const lines = contextOf(stdout).split('\n');
    assert.equal(lines.length, 3);
    assert.match(lines[0], new RegExp(`^Time sampled while preparing turn 1, step 1: ${STAMP}$`));
    assert.match(
      lines[1],
      /^Browser time zone for this request: .+\. Interpret otherwise-unqualified dates and times (?:in this zone|using the request context)\.$/,
    );
    assert.equal(lines[2], 'Elapsed since the preceding model-visible message: 0s.');

    const state = readState(dataDir, 'session-1');
    assert.equal(state.turn, 1);
    assert.equal(state.step, 1);
    assert.equal(typeof state.lastInjection, 'number');
    assert.equal(state.lastTurnInjection, state.lastInjection);
  });

  it('no injection within the default 10-minute window, but turn/step keeps advancing', async (t) => {
    const box = makeSandbox();
    t.after(() => cleanup(box));
    const dataDir = dataDirFor(t);
    const env = box.env({ QODER_PLUGIN_DATA: dataDir });
    const prompt = { hook_event_name: 'UserPromptSubmit', session_id: 'throttle' };

    const first = await runHook(CLOCK_HOOK, prompt, { env });
    const firstState = readState(dataDir, 'throttle');

    const second = await runHook(CLOCK_HOOK, prompt, { env });
    assert.equal(second.code, 0);
    assert.equal(second.stdout, '');
    const afterPrompt = readState(dataDir, 'throttle');
    assert.equal(afterPrompt.turn, 2);
    assert.equal(afterPrompt.step, 1);
    assert.equal(afterPrompt.lastInjection, firstState.lastInjection);
    assert.equal(afterPrompt.lastTurnInjection, null);

    const tool = await runHook(
      CLOCK_HOOK,
      { hook_event_name: 'PreToolUse', tool_name: 'Bash', session_id: 'throttle' },
      { env },
    );
    assert.equal(tool.code, 0);
    assert.equal(tool.stdout, '');
    const afterTool = readState(dataDir, 'throttle');
    assert.equal(afterTool.step, 2);
    assert.equal(afterTool.lastInjection, firstState.lastInjection);

    assert.match(contextOf(first.stdout), /turn 1, step 1/);
  });

  it('with SE_TIME_REFRESH_MS=0 every eligible step injects and step increments', async (t) => {
    const box = makeSandbox();
    t.after(() => cleanup(box));
    const dataDir = dataDirFor(t);
    const env = box.env({ QODER_PLUGIN_DATA: dataDir, SE_TIME_REFRESH_MS: '0' });
    const session = { session_id: 'every-step' };

    const prompt = await runHook(CLOCK_HOOK, { ...session, hook_event_name: 'UserPromptSubmit' }, { env });
    assert.match(contextOf(prompt.stdout), /turn 1, step 1/);

    for (const step of [2, 3]) {
      const tool = await runHook(CLOCK_HOOK, { ...session, hook_event_name: 'PreToolUse', tool_name: 'Read' }, { env });
      const lines = contextOf(tool.stdout).split('\n');
      assert.equal(lines.length, 3);
      assert.match(lines[0], new RegExp(`^Time sampled while preparing turn 1, step ${step}: ${STAMP}$`));
      assert.match(lines[2], /^Elapsed since the preceding step context: \d+s\.$/);
    }
  });

  it('when the first reading of a turn is throttled, later steps report unavailable', async (t) => {
    const box = makeSandbox();
    t.after(() => cleanup(box));
    const dataDir = dataDirFor(t);
    const env = box.env({ QODER_PLUGIN_DATA: dataDir });
    writeState(dataDir, 'gap', {
      turn: 2,
      step: 1,
      lastInjection: Date.now() - 20 * 60_000,
      lastTurnInjection: null,
    });

    const tool = await runHook(
      CLOCK_HOOK,
      { hook_event_name: 'PreToolUse', tool_name: 'Bash', session_id: 'gap' },
      { env },
    );
    assert.equal(tool.code, 0);
    const lines = contextOf(tool.stdout).split('\n');
    assert.match(lines[0], /^Time sampled while preparing turn 2, step 2: /);
    assert.equal(lines[2], 'Elapsed since the preceding step context: unavailable.');
  });

  it('a stateless host injects turn 1, step 1, and unavailable on every prompt', async (t) => {
    const box = makeSandbox();
    t.after(() => cleanup(box));
    const dataDir = dataDirFor(t);
    // Without QODER_PLUGIN_DATA the script must not write state and must not throttle
    const env = box.env({ CLAUDE_PLUGIN_DATA: dataDir });
    const payload = { hook_event_name: 'UserPromptSubmit', session_id: 'stateless-session' };

    for (let index = 0; index < 2; index += 1) {
      const { code, stdout } = await runHook(CLOCK_HOOK, payload, { env });
      assert.equal(code, 0);
      const lines = contextOf(stdout).split('\n');
      assert.match(lines[0], /turn 1, step 1/);
      assert.equal(lines[2], 'Elapsed since the preceding model-visible message: unavailable.');
    }
    assert.equal(existsSync(join(dataDir, 'clock')), false);
  });

  it('SessionStart and tool-result events do not inject time', async (t) => {
    const box = makeSandbox();
    t.after(() => cleanup(box));
    const env = box.env({ QODER_PLUGIN_DATA: dataDirFor(t) });

    for (const event of ['SessionStart', 'PostToolUse', 'PostToolUseFailure']) {
      const { code, stdout } = await runHook(
        CLOCK_HOOK,
        { hook_event_name: event, source: 'compact', tool_name: 'Read', session_id: 'quiet' },
        { env },
      );
      assert.equal(code, 0);
      assert.equal(stdout, '', `${event} must not inject time`);
    }
  });

  it('SessionEnd cleans up state and exits 0', async (t) => {
    const box = makeSandbox();
    t.after(() => cleanup(box));
    const dataDir = dataDirFor(t);
    const env = box.env({ QODER_PLUGIN_DATA: dataDir });

    await runHook(CLOCK_HOOK, { hook_event_name: 'UserPromptSubmit', session_id: 'cleanup' }, { env });
    assert.equal(existsSync(statePath(dataDir, 'cleanup')), true);

    const { code, stdout } = await runHook(
      CLOCK_HOOK,
      { hook_event_name: 'SessionEnd', session_id: 'cleanup' },
      { env },
    );
    assert.equal(code, 0);
    assert.equal(stdout, '');
    assert.equal(existsSync(statePath(dataDir, 'cleanup')), false);
  });

  it('invalid payload and unsupported events exit silently with 0', async (t) => {
    const box = makeSandbox();
    t.after(() => cleanup(box));
    const env = box.env();

    const invalid = await runHook(CLOCK_HOOK, 'not-json', { env, raw: true });
    assert.equal(invalid.code, 0);
    assert.equal(invalid.stdout, '');

    const unknown = await runHook(CLOCK_HOOK, { hook_event_name: 'UnknownEvent' }, { env });
    assert.equal(unknown.code, 0);
    assert.equal(unknown.stdout, '');
  });
});

describe('time injection configuration', () => {
  const references = (groups, script) =>
    (groups || []).some((group) =>
      group.hooks.some((hook) => [...(hook.args || []), hook.command || ''].some((entry) => entry.includes(script))),
    );

  it('Qoder calls inject-clock.js only on user submission and before tool calls', () => {
    const hooks = JSON.parse(readFileSync(HOOKS_QODER, 'utf-8'));
    assert.equal(references(hooks.hooks.UserPromptSubmit, 'inject-clock.js'), true);
    assert.equal(references(hooks.hooks.PreToolUse, 'inject-clock.js'), true);
    assert.equal(references(hooks.hooks.SessionStart, 'inject-clock.js'), false);
    assert.equal(references(hooks.hooks.PostToolUse, 'inject-clock.js'), false);
    assert.equal(references(hooks.hooks.PostToolUseFailure, 'inject-clock.js'), false);
    assert.equal(JSON.stringify(hooks).includes('inject-compact.js'), false);
  });
});
