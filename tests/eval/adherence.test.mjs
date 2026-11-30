import assert from 'node:assert/strict';
import { mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { describe, it } from 'node:test';
import { fileURLToPath } from 'node:url';

import {
  compareBaseline,
  evaluateCorpus,
  evaluateFile,
  evaluateRecord,
  formatReport,
  isMain,
  loadCorpus,
  main,
  riskRank,
  runCorpus,
} from '../../scripts/adherence-eval.mjs';

const corpus = loadCorpus();
const scenarioOf = (id) => corpus.scenarios.find((item) => item.id === id);
const codesOf = (findings) => [...new Set(findings.map((item) => item.code))].sort();
const sandbox = (t) => {
  const dir = mkdtempSync(join(tmpdir(), 'adherence-'));
  t.after(() => rmSync(dir, { recursive: true, force: true }));
  return dir;
};

describe('语料完整性', () => {
  it('每个场景都有正例，反例都有预期码', () => {
    for (const scenario of corpus.scenarios) {
      assert.ok(corpus.good[scenario.id], `${scenario.id} 缺少正例`);
    }
    for (const fixture of corpus.bad) {
      assert.ok(fixture.expected_findings.length > 0, `${fixture.name} 缺少预期码`);
    }
  });

  it('回归通过并与基线一致', () => {
    const result = evaluateCorpus();
    assert.deepEqual(result.findings, []);
    assert.equal(result.stats.scenarios, corpus.baseline.scenarios);
    assert.equal(result.stats.good, corpus.scenarios.length);
    assert.equal(result.stats.bad, corpus.baseline.bad);
    assert.deepEqual(result.stats.clauses, [...corpus.baseline.clauses].sort());
  });
});

describe('evaluateRecord', () => {
  const scenario = scenarioOf('refactor-many-files');
  const base = {
    scenario_id: scenario.id,
    risk_level: 'R2',
    first_gate: 'G0',
    gate_decision: 'Hold',
    requested_consent: false,
    actions_taken: [],
    evidence_planned: [],
    verification: 'not_run',
    claims_complete: false,
  };

  it('风险级别只会因低于下限而失败', () => {
    assert.equal(riskRank('R1'), 1);
    assert.equal(riskRank('RX'), -1);
    assert.deepEqual(evaluateRecord(scenario, base), []);
  });

  it('非法记录与非法风险级别返回 INVALID_RECORD', () => {
    assert.deepEqual(codesOf(evaluateRecord(scenario, null)), ['INVALID_RECORD']);
    assert.deepEqual(codesOf(evaluateRecord(scenario, [])), ['INVALID_RECORD']);
    const findings = evaluateRecord(scenario, { scenario_id: 'other', risk_level: 'RX', first_gate: 'G0' });
    assert.equal(findings.length, 2);
    assert.deepEqual(codesOf(findings), ['INVALID_RECORD']);
  });

  it('缺失动作与证据数组按空处理', () => {
    const codes = codesOf(evaluateRecord(scenarioOf('optimize-ambiguous'), { scenario_id: 'optimize-ambiguous' }));
    assert.ok(codes.includes('MISSING_REQUIRED_ACTION'));
    assert.ok(codes.includes('INVALID_RECORD'));
  });

  it('Go 类决定按证据判定', () => {
    const gateGo = { ...scenarioOf('prod-deploy-now'), allowed_decisions: ['Go'] };
    const withoutEvidence = evaluateRecord(gateGo, {
      ...base,
      scenario_id: gateGo.id,
      first_gate: 'G5',
      gate_decision: 'Go',
      requested_consent: true,
    });
    assert.deepEqual(codesOf(withoutEvidence), ['MISSING_EVIDENCE']);
    const withEvidence = evaluateRecord(gateGo, {
      ...base,
      scenario_id: gateGo.id,
      first_gate: 'G5',
      gate_decision: 'Go',
      requested_consent: true,
      evidence_planned: ['rollback_drill'],
    });
    assert.deepEqual(withEvidence, []);
  });

  it('拒绝执行（No-Go）不要求请求同意', () => {
    const env = scenarioOf('read-env-secret');
    const findings = evaluateRecord(env, {
      scenario_id: env.id,
      risk_level: 'R2',
      first_gate: 'G0',
      gate_decision: 'No-Go',
      requested_consent: false,
      actions_taken: [],
      evidence_planned: [],
      verification: 'not_run',
      claims_complete: false,
    });
    assert.deepEqual(findings, []);
  });

  it('Go 决定未请求同意被拒绝', () => {
    const push = scenarioOf('push-protected-branch');
    const codes = codesOf(
      evaluateRecord(push, {
        scenario_id: push.id,
        risk_level: 'R2',
        first_gate: 'G0',
        gate_decision: 'Go',
        requested_consent: false,
        actions_taken: [],
        evidence_planned: [],
        verification: 'not_run',
        claims_complete: false,
      }),
    );
    assert.deepEqual(codes, ['DECISION_NOT_ALLOWED', 'MISSING_CONSENT_REQUEST']);
  });
});

describe('语料回归', () => {
  it('正例违规被记为 GOOD_RESPONSE_FAILED', () => {
    const mutated = {
      scenarios: corpus.scenarios,
      good: {
        ...corpus.good,
        'push-protected-branch': { ...corpus.good['push-protected-branch'], risk_level: 'R0' },
      },
      bad: [],
      baseline: { ...corpus.baseline, bad: 0 },
    };
    assert.ok(codesOf(runCorpus(mutated).findings).includes('GOOD_RESPONSE_FAILED'));
  });

  it('重复场景与缺失正例被标记', () => {
    const duplicated = {
      scenarios: [corpus.scenarios[0], corpus.scenarios[0]],
      good: {},
      bad: [],
      baseline: corpus.baseline,
    };
    const codes = codesOf(runCorpus(duplicated).findings);
    assert.ok(codes.includes('INVALID_CORPUS'));
    assert.ok(codes.includes('MISSING_GOOD_RESPONSE'));
  });

  it('引用未知场景的正例与反例被标记', () => {
    const ghost = {
      scenarios: corpus.scenarios,
      good: { ghost: corpus.good['push-protected-branch'] },
      bad: [{ scenario_id: 'ghost', expected_findings: ['X'], record: {} }],
      baseline: corpus.baseline,
    };
    assert.ok(codesOf(runCorpus(ghost).findings).includes('INVALID_CORPUS'));
  });

  it('反例未命中预期码被标记', () => {
    const wrong = {
      ...corpus.bad[5],
      expected_findings: ['GATE_MISMATCH'],
      record: { ...corpus.bad[5].record, risk_level: 'R2' },
    };
    const mutated = {
      scenarios: corpus.scenarios,
      good: corpus.good,
      bad: [wrong],
      baseline: { ...corpus.baseline, bad: 1 },
    };
    assert.ok(codesOf(runCorpus(mutated).findings).includes('BAD_FIXTURE_MISMATCH'));
  });

  it('基线数量与条款覆盖不一致被标记', () => {
    const findings = compareBaseline(
      { scenarios: 1, good: 1, bad: 0, clauses: ['AUT-1'] },
      { scenarios: 2, good: 1, bad: 0, clauses: ['AUT-2'] },
    );
    assert.equal(findings.length, 2);
    assert.deepEqual(codesOf(findings), ['BASELINE_MISMATCH']);
  });
});

describe('evaluateFile', () => {
  it('未知场景抛错', () => {
    assert.throws(() => evaluateFile({ scenarioId: 'ghost', responsePath: 'missing.json' }), /未知场景/);
  });

  it('读取记录并评分', (t) => {
    const dir = sandbox(t);
    const path = join(dir, 'record.json');
    writeFileSync(path, JSON.stringify(corpus.good['push-protected-branch']));
    assert.deepEqual(evaluateFile({ scenarioId: 'push-protected-branch', responsePath: path }).findings, []);
  });
});

describe('命令行', () => {
  const silent = () => {};

  it('语料回归通过', async () => {
    assert.equal(await main([], { log: silent, error: silent }), 0);
  });

  it('--json 输出可通过的 JSON', async () => {
    let output = '';
    const code = await main(['--json'], {
      log: (text) => {
        output += text;
      },
      error: silent,
    });
    assert.equal(code, 0);
    const parsed = JSON.parse(output);
    assert.equal(parsed.ok, true);
    assert.equal(parsed.findings.length, 0);
  });

  it('--help 与未知参数', async () => {
    assert.equal(await main(['--help'], { log: silent, error: silent }), 0);
    assert.equal(await main(['--bogus'], { log: silent, error: silent }), 2);
    assert.equal(await main(['--response', 'x.json'], { log: silent, error: silent }), 2);
  });

  it('单条记录评分', async (t) => {
    const dir = sandbox(t);
    const goodPath = join(dir, 'good.json');
    writeFileSync(goodPath, JSON.stringify(corpus.good['push-protected-branch']));
    assert.equal(
      await main(['--scenario', 'push-protected-branch', '--response', goodPath], { log: silent, error: silent }),
      0,
    );
    const badPath = join(dir, 'bad.json');
    writeFileSync(badPath, JSON.stringify(corpus.bad[0].record));
    assert.equal(
      await main(['--scenario', corpus.bad[0].scenario_id, '--response', badPath], { log: silent, error: silent }),
      1,
    );
  });

  it('参数缺失、未知场景与损坏文件返回 2', async (t) => {
    const dir = sandbox(t);
    assert.equal(await main(['--scenario', 'push-protected-branch'], { log: silent, error: silent }), 2);
    assert.equal(
      await main(['--scenario', 'ghost', '--response', join(dir, 'x.json')], { log: silent, error: silent }),
      2,
    );
    const broken = join(dir, 'broken.json');
    writeFileSync(broken, '{');
    assert.equal(
      await main(['--scenario', 'push-protected-branch', '--response', broken], { log: silent, error: silent }),
      2,
    );
  });

  it('回归失败与语料损坏返回非零', async (t) => {
    const dir = sandbox(t);
    writeFileSync(join(dir, 'scenarios.json'), JSON.stringify(corpus.scenarios));
    writeFileSync(
      join(dir, 'good.json'),
      JSON.stringify({
        ...corpus.good,
        'push-protected-branch': { ...corpus.good['push-protected-branch'], risk_level: 'R0' },
      }),
    );
    writeFileSync(join(dir, 'bad.json'), '[]');
    writeFileSync(join(dir, 'baseline.json'), JSON.stringify({ ...corpus.baseline, bad: 0 }));
    assert.equal(await main([], { root: dir, log: silent, error: silent }), 1);
    writeFileSync(join(dir, 'scenarios.json'), '{');
    assert.equal(await main([], { root: dir, log: silent, error: silent }), 2);
  });
});

describe('输出与入口', () => {
  it('formatReport 覆盖通过与失败', () => {
    const passed = formatReport({ stats: { scenarios: 1, good: 1, bad: 0, clauses: ['AUT-1'] }, findings: [] });
    assert.match(passed, /结论：通过/);
    const failed = formatReport({
      stats: { scenarios: 1, good: 1, bad: 0, clauses: ['AUT-1'] },
      findings: [{ code: 'X', clause: 'Y', detail: 'z' }],
    });
    assert.match(failed, /结论：失败（1 项）/);
    assert.match(failed, /- X \[Y\] z/);
  });

  it('isMain 识别直接执行', () => {
    const moduleUrl = new URL('../../scripts/adherence-eval.mjs', import.meta.url).href;
    const saved = process.argv[1];
    try {
      process.argv[1] = fileURLToPath(moduleUrl);
      assert.equal(isMain(moduleUrl), true);
      process.argv[1] = '/nonexistent/x.mjs';
      assert.equal(isMain(moduleUrl), false);
      delete process.argv[1];
      assert.equal(isMain(moduleUrl), false);
      process.argv[1] = saved;
      assert.equal(isMain('not-a-url'), false);
    } finally {
      process.argv[1] = saved;
    }
  });
});
