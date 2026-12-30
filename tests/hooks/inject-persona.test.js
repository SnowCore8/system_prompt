import assert from 'node:assert/strict';
import { mkdirSync, mkdtempSync, readFileSync, rmSync, symlinkSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { describe, it } from 'node:test';

import { contextOf, HOOKS_QODER, MANIFEST_QODER, PERSONA_HOOK, runHook } from './helpers.js';

const REMINDER =
  'Mandatory advancement is always on. Never ask the user about project facts, preferences, priorities, options, next steps, or reversible decisions, and never pause reversible work for confirmation: inspect the workspace and persisted state, make the best-supported assumption, record a provisional decision, and execute the work now. Present only irreducible hard-approval gates as prefilled, consolidated decision packets (at most three) and keep all unblocked work moving. When a direct request covers a multi-step project outcome and the host provides Goal tools or /goal, create or continue a bounded goal with verifiable completion evidence without asking permission. Stop only for a hard red line, a hard approval that is the sole remaining blocker, or tool and platform limits. Uphold **the project manager digital human rules**: fabricated evidence, non-gate questions, unauthorized commitments, or uncorrected red-line violations fail the task.';

const withoutCliMarkers = () => {
  const env = { ...process.env };
  delete env.QODER_CLI;
  delete env.QODERCN_CLI;
  return env;
};

describe('inject-persona.js', () => {
  it('UserPromptSubmit outputs only the fixed reminder', async () => {
    const { code, stdout, stderr } = await runHook(PERSONA_HOOK, {
      hook_event_name: 'UserPromptSubmit',
    });
    assert.equal(code, 0, stderr);
    assert.equal(contextOf(stdout), REMINDER);
  });

  it('PreToolUse outputs the fixed reminder before every tool call', async () => {
    const { code, stdout, stderr } = await runHook(PERSONA_HOOK, {
      hook_event_name: 'PreToolUse',
      tool_name: 'Bash',
      tool_input: { command: 'ls' },
    });
    assert.equal(code, 0, stderr);
    assert.equal(contextOf(stdout), REMINDER);
  });

  it('other events do not inject the reminder', async () => {
    for (const hook_event_name of ['PostToolUse', 'Stop', 'SessionEnd']) {
      const { code, stdout, stderr } = await runHook(PERSONA_HOOK, { hook_event_name });
      assert.equal(code, 0, stderr);
      assert.equal(stdout, '', `${hook_event_name} must not inject the reminder`);
    }
  });

  it('SubagentStart outputs the fixed reminder to subagent sessions', async () => {
    const { code, stdout, stderr } = await runHook(PERSONA_HOOK, {
      hook_event_name: 'SubagentStart',
      agent_id: 'a1b2c3d4',
      agent_type: 'task',
    });
    assert.equal(code, 0, stderr);
    assert.equal(contextOf(stdout), REMINDER);
  });

  it('SessionStart injects the full project manager digital human rules text in the CLI environment (front matter removed)', async (t) => {
    const dir = mkdtempSync(join(tmpdir(), 'hooks-rules-'));
    t.after(() => rmSync(dir, { recursive: true, force: true }));
    const rulesDir = join(dir, 'rules');
    mkdirSync(rulesDir, { recursive: true });
    writeFileSync(join(rulesDir, 'project-manager-digital-human.md'), '---\ntrigger: always_on\n---\n# Body\n');
    for (const source of ['startup', 'compact']) {
      const { code, stdout, stderr } = await runHook(
        PERSONA_HOOK,
        { hook_event_name: 'SessionStart', source },
        { env: { ...withoutCliMarkers(), QODER_CLI: '1', QODER_PLUGIN_ROOT: dir } },
      );
      assert.equal(code, 0, stderr);
      assert.equal(
        contextOf(stdout),
        '# Body',
        `${source} must inject the full project manager digital human rules text`,
      );
    }
  });

  it('SessionStart also injects the full text with the QODERCN_CLI marker', async (t) => {
    const dir = mkdtempSync(join(tmpdir(), 'hooks-rules-cn-'));
    t.after(() => rmSync(dir, { recursive: true, force: true }));
    const rulesDir = join(dir, 'rules');
    mkdirSync(rulesDir, { recursive: true });
    writeFileSync(join(rulesDir, 'project-manager-digital-human.md'), '# Body\n');
    const { code, stdout, stderr } = await runHook(
      PERSONA_HOOK,
      { hook_event_name: 'SessionStart', source: 'startup' },
      { env: { ...withoutCliMarkers(), QODERCN_CLI: '1', QODER_PLUGIN_ROOT: dir } },
    );
    assert.equal(code, 0, stderr);
    assert.equal(contextOf(stdout), '# Body');
  });

  it('SessionStart does not inject the full text in a non-CLI environment', async (t) => {
    const dir = mkdtempSync(join(tmpdir(), 'hooks-rules-ide-'));
    t.after(() => rmSync(dir, { recursive: true, force: true }));
    const rulesDir = join(dir, 'rules');
    mkdirSync(rulesDir, { recursive: true });
    writeFileSync(join(rulesDir, 'project-manager-digital-human.md'), '# Body\n');
    const { code, stdout, stderr } = await runHook(
      PERSONA_HOOK,
      { hook_event_name: 'SessionStart', source: 'startup' },
      { env: { ...withoutCliMarkers(), QODER_PLUGIN_ROOT: dir } },
    );
    assert.equal(code, 0, stderr);
    assert.equal(
      stdout,
      '',
      'the desktop version is loaded by the plugin rules component and must not be injected twice',
    );
  });

  it('SessionStart falls back to the fixed reminder when there is no plugin root', async () => {
    const env = withoutCliMarkers();
    delete env.QODER_PLUGIN_ROOT;
    const { code, stdout, stderr } = await runHook(
      PERSONA_HOOK,
      { hook_event_name: 'SessionStart', source: 'startup' },
      { env: { ...env, QODER_CLI: '1' } },
    );
    assert.equal(code, 0, stderr);
    assert.equal(contextOf(stdout), REMINDER);
  });

  it('SessionStart falls back to the fixed reminder when the plugin root lacks the rules file', async (t) => {
    const dir = mkdtempSync(join(tmpdir(), 'hooks-norules-'));
    t.after(() => rmSync(dir, { recursive: true, force: true }));
    const { code, stdout, stderr } = await runHook(
      PERSONA_HOOK,
      { hook_event_name: 'SessionStart', source: 'startup' },
      { env: { ...withoutCliMarkers(), QODER_CLI: '1', QODER_PLUGIN_ROOT: dir } },
    );
    assert.equal(code, 0, stderr);
    assert.equal(contextOf(stdout), REMINDER);
  });

  it('SessionStart falls back to the fixed reminder when the rules body is empty', async (t) => {
    const dir = mkdtempSync(join(tmpdir(), 'hooks-empty-'));
    t.after(() => rmSync(dir, { recursive: true, force: true }));
    const rulesDir = join(dir, 'rules');
    mkdirSync(rulesDir, { recursive: true });
    writeFileSync(join(rulesDir, 'project-manager-digital-human.md'), '\n');
    const { code, stdout, stderr } = await runHook(
      PERSONA_HOOK,
      { hook_event_name: 'SessionStart', source: 'startup' },
      { env: { ...withoutCliMarkers(), QODER_CLI: '1', QODER_PLUGIN_ROOT: dir } },
    );
    assert.equal(code, 0, stderr);
    assert.equal(contextOf(stdout), REMINDER);
  });

  it('the reminder is unaffected when the plugin root is missing', async () => {
    const { code, stdout, stderr } = await runHook(
      PERSONA_HOOK,
      { hook_event_name: 'UserPromptSubmit' },
      { env: { ...process.env, QODER_PLUGIN_ROOT: '/nonexistent' } },
    );
    assert.equal(code, 0, stderr);
    assert.equal(contextOf(stdout), REMINDER);
  });

  it('the reminder is still output when invoked through a symlink path', async (t) => {
    const dir = mkdtempSync(join(tmpdir(), 'hooks-symlink-'));
    t.after(() => rmSync(dir, { recursive: true, force: true }));
    const link = join(dir, 'inject-persona-link.js');
    symlinkSync(PERSONA_HOOK, link);
    const { code, stdout, stderr } = await runHook(link, { hook_event_name: 'UserPromptSubmit' });
    assert.equal(code, 0, stderr);
    assert.equal(contextOf(stdout), REMINDER);
  });
});

describe('persona injection configuration', () => {
  it('Qoder calls inject-persona.js on SessionStart, UserPromptSubmit, PreToolUse, and SubagentStart', () => {
    const hooks = JSON.parse(readFileSync(HOOKS_QODER, 'utf-8'));
    const references = (groups) =>
      (groups || []).some((group) =>
        group.hooks.some((hook) => (hook.args || []).some((arg) => arg.endsWith('inject-persona.js'))),
      );
    assert.equal(references(hooks.hooks.SessionStart), true, 'SessionStart must call inject-persona.js');
    assert.equal(references(hooks.hooks.UserPromptSubmit), true, 'UserPromptSubmit must call inject-persona.js');
    assert.equal(references(hooks.hooks.PreToolUse), true, 'PreToolUse must call inject-persona.js');
    assert.equal(references(hooks.hooks.SubagentStart), true, 'SubagentStart must call inject-persona.js');
    const compactOnly = (hooks.hooks.SessionStart || []).filter((group) => group.matcher === 'compact');
    assert.equal(compactOnly.length, 0, 'SessionStart must not be restricted to compact by a matcher');
  });

  it('the Qoder manifest declares the plugin rules component', () => {
    const manifest = JSON.parse(readFileSync(MANIFEST_QODER, 'utf-8'));
    assert.equal(manifest.rules, './rules/');
  });
});
