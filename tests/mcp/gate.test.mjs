import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import test from 'node:test';
import { fileURLToPath } from 'node:url';

import { checkGate, GATE_EVIDENCE } from '../../mcp/src/tools.mjs';

const CHARTER = join(dirname(fileURLToPath(import.meta.url)), '..', '..', 'rules', 'global-user-constraints.md');

test('证据键与全局用户约束 2.2 门禁表逐项一致', () => {
  const text = readFileSync(CHARTER, 'utf8');
  const start = text.indexOf('### 2.2 门禁');
  assert.ok(start >= 0, '未找到 2.2 门禁节');
  const rest = text.slice(start);
  const end = rest.indexOf('\n### ', 1);
  const section = end === -1 ? rest : rest.slice(0, end);
  const rows = new Map();
  for (const line of section.split('\n')) {
    const match = line.match(/^\| (G\d)[^|]*\|[^|]*\| ([^|]+) \|/);
    if (!match) continue;
    rows.set(
      match[1],
      match[2].split('、').map((item) => item.trim()),
    );
  }
  assert.deepEqual([...rows.keys()].sort(), Object.keys(GATE_EVIDENCE).sort());
  for (const [gate, labels] of rows) {
    assert.deepEqual(Object.values(GATE_EVIDENCE[gate]), labels, `${gate} 证据项与全局用户约束不一致`);
  }
});

test('完整证据的 Go 记录可放行', () => {
  const result = checkGate({ gate: 'G0', decision: 'Go', evidence: Object.keys(GATE_EVIDENCE.G0) });
  assert.equal(result.ready_for_go, true);
  assert.deepEqual(result.missing_evidence, []);
  assert.deepEqual(result.problems, []);
});

test('缺失证据与未知键被报告', () => {
  const result = checkGate({ gate: 'G4', decision: 'Go', evidence: ['test_output', 'made_up'] });
  assert.equal(result.ready_for_go, false);
  assert.ok(result.missing_evidence.includes('independent_review'));
  assert.deepEqual(result.unknown_evidence, ['made_up']);
});

test('Conditional Go 缺少条件字段被拒绝', () => {
  const result = checkGate({
    gate: 'G4',
    decision: 'Conditional Go',
    evidence: Object.keys(GATE_EVIDENCE.G4),
    conditions: '补齐安全结论',
    owner: '质量',
  });
  assert.equal(result.ready_for_go, false);
  assert.deepEqual(result.missing_conditional_fields, ['due', 'closureEvidence']);
});

test('Hold 不放行，非法决定与未知门禁被报告', () => {
  assert.equal(checkGate({ gate: 'G5', decision: 'Hold', evidence: [] }).ready_for_go, false);
  const invalid = checkGate({ gate: 'G5', decision: 'Defer', evidence: [] });
  assert.equal(invalid.ready_for_go, false);
  assert.ok(invalid.problems.some((text) => text.includes('六种')));
  const unknownGate = checkGate({ gate: 'G9', decision: 'Go', evidence: [] });
  assert.ok(unknownGate.problems.some((text) => text.includes('未知门禁')));
});
