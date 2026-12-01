import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { describe, it } from 'node:test';

import {
  CONSTRAINTS_HOOK,
  contextOf,
  HOOKS_QODER,
  HOOKS_QWEN,
  MANIFEST_QODER,
  MANIFEST_QWEN,
  MCP_QODER,
  runHook,
} from './helpers.js';

const REMINDER = 'Never violate global user constraints';

describe('inject-constraints.js', () => {
  it('UserPromptSubmit 只输出固定提醒', async () => {
    const { code, stdout, stderr } = await runHook(CONSTRAINTS_HOOK, {
      hook_event_name: 'UserPromptSubmit',
    });
    assert.equal(code, 0, stderr);
    assert.equal(contextOf(stdout), REMINDER);
  });

  it('SessionStart 不再注入全局用户约束全文', async () => {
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
});

describe('约束注入配置', () => {
  it('Qoder 只在 UserPromptSubmit 调用 inject-constraints.js', () => {
    const hooks = JSON.parse(readFileSync(HOOKS_QODER, 'utf-8'));
    for (const group of hooks.hooks.SessionStart || []) {
      for (const hook of group.hooks) {
        assert.equal(
          (hook.args || []).some((arg) => arg.endsWith('inject-constraints.js')),
          false,
          'SessionStart 不应再注入全文',
        );
      }
    }
    const referenced = hooks.hooks.UserPromptSubmit.some((group) =>
      group.hooks.some((hook) => (hook.args || []).some((arg) => arg.endsWith('inject-constraints.js'))),
    );
    assert.equal(referenced, true, 'UserPromptSubmit 应调用 inject-constraints.js');
  });

  it('Qwen 不再通过 hook 注入约束', () => {
    const hooks = JSON.parse(readFileSync(HOOKS_QWEN, 'utf-8'));
    assert.equal(JSON.stringify(hooks).includes('inject-constraints.js'), false);
    assert.equal(JSON.stringify(hooks).includes('inject-clock.js'), true);
  });

  it('Qwen 清单用 contextFileName 加载约束', () => {
    const manifest = JSON.parse(readFileSync(MANIFEST_QWEN, 'utf-8'));
    assert.deepEqual(manifest.contextFileName, ['constraints/global-user-constraints.md']);
  });

  it('Qoder 清单声明插件 rules 组件', () => {
    const manifest = JSON.parse(readFileSync(MANIFEST_QODER, 'utf-8'));
    assert.equal(manifest.rules, './rules/');
  });

  it('Qoder 清单声明并指向内置 MCP 服务器', () => {
    const manifest = JSON.parse(readFileSync(MANIFEST_QODER, 'utf-8'));
    assert.equal(manifest.mcpServers, './.mcp.json');
    const mcp = JSON.parse(readFileSync(MCP_QODER, 'utf-8'));
    const server = mcp.mcpServers['se-governance'];
    assert.equal(server.command, 'node');
    assert.deepEqual(server.args, ['$' + '{QODER_PLUGIN_ROOT}/mcp/se-mcp.mjs']);
  });

  it('Qwen 扩展声明并指向内置 MCP 服务器', () => {
    const manifest = JSON.parse(readFileSync(MANIFEST_QWEN, 'utf-8'));
    const server = manifest.mcpServers['se-governance'];
    assert.equal(server.command, 'node');
    const expected = ['$' + '{extensionPath}', '$' + '{/}mcp', '$' + '{/}se-mcp.mjs'].join('');
    assert.deepEqual(server.args, [expected]);
  });
});
