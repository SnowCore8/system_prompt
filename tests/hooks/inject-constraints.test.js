import assert from 'node:assert/strict';
import { mkdirSync, mkdtempSync, readFileSync, rmSync, symlinkSync, writeFileSync } from 'node:fs';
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
  'Proceed within the task scope and workspace without asking; stop only at critical decision points. Never violate **global user constraints**; red-line violations that are not recognized and corrected fail the task.';

const withoutCliMarkers = () => {
  const env = { ...process.env };
  delete env.QODER_CLI;
  delete env.QODERCN_CLI;
  return env;
};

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

  it('SessionStart 在 CLI 环境注入约束全文（去掉 front matter）', async (t) => {
    const dir = mkdtempSync(join(tmpdir(), 'hooks-rules-'));
    t.after(() => rmSync(dir, { recursive: true, force: true }));
    const rulesDir = join(dir, 'rules');
    mkdirSync(rulesDir, { recursive: true });
    writeFileSync(join(rulesDir, 'global-user-constraints.md'), '---\ntrigger: always_on\n---\n# 正文\n');
    for (const source of ['startup', 'compact']) {
      const { code, stdout, stderr } = await runHook(
        CONSTRAINTS_HOOK,
        { hook_event_name: 'SessionStart', source },
        { env: { ...withoutCliMarkers(), QODER_CLI: '1', QODER_PLUGIN_ROOT: dir } },
      );
      assert.equal(code, 0, stderr);
      assert.equal(contextOf(stdout), '# 正文', `${source} 应注入约束全文`);
    }
  });

  it('SessionStart 以 QODERCN_CLI 标记同样注入全文', async (t) => {
    const dir = mkdtempSync(join(tmpdir(), 'hooks-rules-cn-'));
    t.after(() => rmSync(dir, { recursive: true, force: true }));
    const rulesDir = join(dir, 'rules');
    mkdirSync(rulesDir, { recursive: true });
    writeFileSync(join(rulesDir, 'global-user-constraints.md'), '# 正文\n');
    const { code, stdout, stderr } = await runHook(
      CONSTRAINTS_HOOK,
      { hook_event_name: 'SessionStart', source: 'startup' },
      { env: { ...withoutCliMarkers(), QODERCN_CLI: '1', QODER_PLUGIN_ROOT: dir } },
    );
    assert.equal(code, 0, stderr);
    assert.equal(contextOf(stdout), '# 正文');
  });

  it('SessionStart 非 CLI 环境不注入全文', async (t) => {
    const dir = mkdtempSync(join(tmpdir(), 'hooks-rules-ide-'));
    t.after(() => rmSync(dir, { recursive: true, force: true }));
    const rulesDir = join(dir, 'rules');
    mkdirSync(rulesDir, { recursive: true });
    writeFileSync(join(rulesDir, 'global-user-constraints.md'), '# 正文\n');
    const { code, stdout, stderr } = await runHook(
      CONSTRAINTS_HOOK,
      { hook_event_name: 'SessionStart', source: 'startup' },
      { env: { ...withoutCliMarkers(), QODER_PLUGIN_ROOT: dir } },
    );
    assert.equal(code, 0, stderr);
    assert.equal(stdout, '', '桌面版由插件 rules 组件加载，不应重复注入');
  });

  it('SessionStart 无插件根时退回固定提醒', async () => {
    const env = withoutCliMarkers();
    delete env.QODER_PLUGIN_ROOT;
    const { code, stdout, stderr } = await runHook(
      CONSTRAINTS_HOOK,
      { hook_event_name: 'SessionStart', source: 'startup' },
      { env: { ...env, QODER_CLI: '1' } },
    );
    assert.equal(code, 0, stderr);
    assert.equal(contextOf(stdout), REMINDER);
  });

  it('SessionStart 插件根缺 rules 文件时退回固定提醒', async (t) => {
    const dir = mkdtempSync(join(tmpdir(), 'hooks-norules-'));
    t.after(() => rmSync(dir, { recursive: true, force: true }));
    const { code, stdout, stderr } = await runHook(
      CONSTRAINTS_HOOK,
      { hook_event_name: 'SessionStart', source: 'startup' },
      { env: { ...withoutCliMarkers(), QODER_CLI: '1', QODER_PLUGIN_ROOT: dir } },
    );
    assert.equal(code, 0, stderr);
    assert.equal(contextOf(stdout), REMINDER);
  });

  it('SessionStart 约束正文为空时退回固定提醒', async (t) => {
    const dir = mkdtempSync(join(tmpdir(), 'hooks-empty-'));
    t.after(() => rmSync(dir, { recursive: true, force: true }));
    const rulesDir = join(dir, 'rules');
    mkdirSync(rulesDir, { recursive: true });
    writeFileSync(join(rulesDir, 'global-user-constraints.md'), '\n');
    const { code, stdout, stderr } = await runHook(
      CONSTRAINTS_HOOK,
      { hook_event_name: 'SessionStart', source: 'startup' },
      { env: { ...withoutCliMarkers(), QODER_CLI: '1', QODER_PLUGIN_ROOT: dir } },
    );
    assert.equal(code, 0, stderr);
    assert.equal(contextOf(stdout), REMINDER);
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
  it('Qoder 在 SessionStart、UserPromptSubmit、PreToolUse、SubagentStart 调用 inject-constraints.js', () => {
    const hooks = JSON.parse(readFileSync(HOOKS_QODER, 'utf-8'));
    const references = (groups) =>
      (groups || []).some((group) =>
        group.hooks.some((hook) => (hook.args || []).some((arg) => arg.endsWith('inject-constraints.js'))),
      );
    assert.equal(references(hooks.hooks.SessionStart), true, 'SessionStart 应调用 inject-constraints.js');
    assert.equal(references(hooks.hooks.UserPromptSubmit), true, 'UserPromptSubmit 应调用 inject-constraints.js');
    assert.equal(references(hooks.hooks.PreToolUse), true, 'PreToolUse 应调用 inject-constraints.js');
    assert.equal(references(hooks.hooks.SubagentStart), true, 'SubagentStart 应调用 inject-constraints.js');
    const compactOnly = (hooks.hooks.SessionStart || []).filter((group) => group.matcher === 'compact');
    assert.equal(compactOnly.length, 0, 'SessionStart 不应以 matcher 限定在 compact');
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
