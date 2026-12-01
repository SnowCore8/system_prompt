import assert from 'node:assert/strict';
import test from 'node:test';

import { clauses } from '../../mcp/src/charter.mjs';
import { listSkills } from '../../mcp/src/skills.mjs';
import {
  changeTemplate,
  classifyRisk,
  gateTemplate,
  RELEASE_CHECKLIST,
  RETROSPECTIVE,
  stageAdvice,
} from '../../mcp/src/tools.mjs';

test('全局用户约束条款索引可解析', () => {
  const all = clauses();
  for (const clause of all) {
    assert.ok(clause.id && clause.title, '条款缺少编号或标题');
  }
  assert.ok(all.length >= 50, `条款过少: ${all.length}`);
});

test('风险分级判定', () => {
  assert.equal(classifyRisk({ files: 1 }).level, 'R0');
  assert.equal(classifyRisk({ files: 3 }).level, 'R1');
  assert.equal(classifyRisk({ shared: true }).level, 'R1');
  assert.equal(classifyRisk({ production: true }).level, 'R2');
  assert.equal(classifyRisk({ irreversible: true }).level, 'R2');
});

test('门禁记录模板包含全部字段', () => {
  const text = gateTemplate({
    gate: 'G4',
    decision: 'Conditional Go',
    evidence: '测试输出',
    conditions: '补齐安全结论',
    owner: '质量',
    nextGate: 'G5',
  });
  for (const field of [
    '门禁：G4',
    '决定：Conditional Go',
    '证据：测试输出',
    '条件：补齐安全结论',
    '负责人：质量',
    '下一门禁：G5',
  ]) {
    assert.ok(text.includes(field), `缺少 ${field}`);
  }
});

test('门禁记录模板在无条件时不输出条件行', () => {
  const text = gateTemplate({ gate: 'G4', decision: 'Hold', evidence: '测试输出' });
  assert.ok(!text.includes('条件：'));
});

test('阶段建议映射', () => {
  const advice = stageAdvice('release');
  assert.equal(advice.stage, 'S5');
  assert.equal(advice.gate, 'G5');
  assert.ok(advice.evidence.includes('回滚'));
});

test('阶段建议覆盖八种类型并对未知类型回退受理', () => {
  const kinds = ['question', 'requirement', 'design', 'build', 'verify', 'release', 'operate', 'retire'];
  const gates = kinds.map((kind) => stageAdvice(kind).gate);
  assert.deepEqual(gates, ['G0', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'G7']);
  assert.equal(stageAdvice('unknown').gate, 'G0');
});

test('变更与收尾模板', () => {
  assert.ok(changeTemplate({ baseline: 'A', change: 'B', reason: 'C' }).includes('原基线：A'));
  assert.ok(RELEASE_CHECKLIST.includes('G5'));
  assert.ok(RETROSPECTIVE.includes('收益对照'));
});

test('skill 索引读取', () => {
  const skills = listSkills();
  assert.ok(Array.isArray(skills));
  for (const skill of skills) {
    assert.ok(skill.name && skill.description, '索引项缺少字段');
  }
});
