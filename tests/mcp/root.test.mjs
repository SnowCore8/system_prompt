import assert from 'node:assert/strict';
import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import test from 'node:test';

import { findPackageRoot } from '../../mcp/src/root.mjs';

function workspace(t, name) {
  const root = mkdtempSync(join(tmpdir(), name));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  return root;
}

function addResources(base) {
  mkdirSync(join(base, 'rules'), { recursive: true });
  writeFileSync(join(base, 'rules', 'global-user-constraints.md'), '# 测试全局用户约束\n');
  mkdirSync(join(base, 'skills'), { recursive: true });
}

test('findPackageRoot 识别独立 npm 包布局（resources 与 src 同级）', (t) => {
  const pkg = join(workspace(t, 'se-root-flat-'), 'pkg');
  addResources(pkg);
  mkdirSync(join(pkg, 'src'));
  assert.equal(findPackageRoot(['rules/global-user-constraints.md', 'skills'], join(pkg, 'src')), pkg);
});

test('findPackageRoot 识别 DSH bundle 布局（resources 在 src 的上两级）', (t) => {
  const bundle = join(workspace(t, 'se-root-bundle-'), 'bundle');
  addResources(bundle);
  mkdirSync(join(bundle, 'mcp', 'src'), { recursive: true });
  assert.equal(findPackageRoot(['rules/global-user-constraints.md', 'skills'], join(bundle, 'mcp', 'src')), bundle);
});

test('findPackageRoot 在资源全缺失时退回上两级，不抛错', (t) => {
  const base = join(workspace(t, 'se-root-missing-'), 'pkg');
  mkdirSync(join(base, 'src'), { recursive: true });
  assert.equal(findPackageRoot(['rules/global-user-constraints.md'], join(base, 'src')), join(base, '..'));
});
