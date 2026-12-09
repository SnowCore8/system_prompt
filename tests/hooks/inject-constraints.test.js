import assert from 'node:assert/strict';
import { mkdtempSync, readFileSync, rmSync, symlinkSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { describe, it } from 'node:test';

import {
  CONSTRAINTS_HOOK,
  contextOf,
  HOOKS_QODER,
  HOOKS_QWEN,
  MANIFEST_QODER,
  MANIFEST_QWEN,
  runHook,
} from './helpers.js';

const REMINDER =
  'Never violate **global user constraints**. Any violation must be recognized and corrected, or the task fails.';

describe('inject-constraints.js', () => {
  it('UserPromptSubmit 只输出固定提醒', async () => {
    const { code, stdout, stderr } = await runHook(CONSTRAINTS_HOOK, {
      hook_event_name: 'UserPromptSubmit',
    });
    assert.equal(code, 0, stderr);
    assert.equal(contextOf(stdout), REMINDER);
  });

  it('PreToolUse 在每次工具调用前输出固定提醒', async () => {
    const { code, stdout, stderr } = await runHook(CONSTRAINTS_HOOK, {
      hook_event_name: 'PreToolUse',
      tool_name: 'Bash',
      tool_input: { command: 'ls' },
    });
    assert.equal(code, 0, stderr);
    assert.equal(contextOf(stdout), REMINDER);
  });

  it('其余事件不注入提醒', async () => {
    for (const hook_event_name of ['PostToolUse', 'Stop', 'SessionEnd']) {
      const { code, stdout, stderr } = await runHook(CONSTRAINTS_HOOK, { hook_event_name });
      assert.equal(code, 0, stderr);
      assert.equal(stdout, '', `${hook_event_name} 不应注入提醒`);
    }
  });

  it('SubagentStart 向子代理会话输出固定提醒', async () => {
    const { code, stdout, stderr } = await runHook(CONSTRAINTS_HOOK, {
      hook_event_name: 'SubagentStart',
      agent_id: 'a1b2c3d4',
      agent_type: 'task',
    });
    assert.equal(code, 0, stderr);
    assert.equal(contextOf(stdout), REMINDER);
  });

  it('SessionStart source=compact 单独输出提醒', async () => {
    const { code, stdout, stderr } = await runHook(CONSTRAINTS_HOOK, {
      hook_event_name: 'SessionStart',
      source: 'compact',
    });
    assert.equal(code, 0, stderr);
    assert.equal(contextOf(stdout), REMINDER);
  });

  it('SessionStart startup 不注入提醒', async () => {
    const { code, stdout, stderr } = await runHook(CONSTRAINTS_HOOK, {
      hook_event_name: 'SessionStart',
      source: 'startup',
    });
    assert.equal(code, 0, stderr);
    assert.equal(stdout, '');
  });

  it('缺少插件根时提醒不受影响', async () => {
    const { code, stdout, stderr } = await runHook(
      CONSTRAINTS_HOOK,
      { hook_event_name: 'UserPromptSubmit' },
      { env: { ...process.env, QODER_PLUGIN_ROOT: '/nonexistent' } },
    );
    assert.equal(code, 0, stderr);
    assert.equal(contextOf(stdout), REMINDER);
  });

  it('经软链路径调用时仍输出提醒', async (t) => {
    const dir = mkdtempSync(join(tmpdir(), 'hooks-symlink-'));
    t.after(() => rmSync(dir, { recursive: true, force: true }));
    const link = join(dir, 'inject-constraints-link.js');
    symlinkSync(CONSTRAINTS_HOOK, link);
    const { code, stdout, stderr } = await runHook(link, { hook_event_name: 'UserPromptSubmit' });
    assert.equal(code, 0, stderr);
    assert.equal(contextOf(stdout), REMINDER);
  });
});

describe('约束注入配置', () => {
  it('Qoder 在 UserPromptSubmit、PreToolUse、SubagentStart 与 compact 时调用 inject-constraints.js', () => {
    const hooks = JSON.parse(readFileSync(HOOKS_QODER, 'utf-8'));
    const references = (groups) =>
      (groups || []).some((group) =>
        group.hooks.some((hook) => (hook.args || []).some((arg) => arg.endsWith('inject-constraints.js'))),
      );
    assert.equal(references(hooks.hooks.UserPromptSubmit), true, 'UserPromptSubmit 应调用 inject-constraints.js');
    assert.equal(references(hooks.hooks.PreToolUse), true, 'PreToolUse 应调用 inject-constraints.js');
    assert.equal(references(hooks.hooks.SubagentStart), true, 'SubagentStart 应调用 inject-constraints.js');
    const compact = hooks.hooks.SessionStart.filter((group) => group.matcher === 'compact');
    assert.equal(references(compact), true, 'compact 组应调用 inject-constraints.js');
    const startup = hooks.hooks.SessionStart.filter((group) => group.matcher !== 'compact');
    assert.equal(references(startup), false, '非 compact 的 SessionStart 不注入提醒');
  });

  it('Qwen 在 UserPromptSubmit 同时调用提醒与时间脚本', () => {
    const hooks = JSON.parse(readFileSync(HOOKS_QWEN, 'utf-8'));
    const json = JSON.stringify(hooks);
    assert.equal(json.includes('inject-constraints.js'), true);
    assert.equal(json.includes('inject-clock.js'), true);
  });

  it('Qwen 清单用 contextFileName 加载约束', () => {
    const manifest = JSON.parse(readFileSync(MANIFEST_QWEN, 'utf-8'));
    assert.deepEqual(manifest.contextFileName, ['constraints/global-user-constraints.md']);
  });

  it('Qoder 清单声明插件 rules 组件', () => {
    const manifest = JSON.parse(readFileSync(MANIFEST_QODER, 'utf-8'));
    assert.equal(manifest.rules, './rules/');
  });
});
