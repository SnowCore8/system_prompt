#!/usr/bin/env node
/**
 * Hook cold-start latency benchmark: runs the user prompt reminder script with a temporary HOME, reports p50/p95, and enforces the budget.
 */
import { spawnSync } from 'node:child_process';
import { mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const REPO = join(dirname(fileURLToPath(import.meta.url)), '..');
const PLUGIN = join(REPO, 'plugin');
const SCRIPT = join(PLUGIN, 'shared', 'scripts', 'inject-constraints.js');
const BUDGET_MS = 500;
const ITERATIONS = 20;
const PAYLOAD = JSON.stringify({ hook_event_name: 'UserPromptSubmit' });

const home = mkdtempSync(join(tmpdir(), 'hook-bench-'));
const env = { ...process.env, HOME: home, USERPROFILE: home, QODER_PLUGIN_ROOT: PLUGIN };
for (const name of ['QODER_PLUGIN_DATA', 'QODERCN_CONFIG_DIR', 'QODER_CONFIG_DIR', 'QODER_PROJECT_DIR'])
  delete env[name];

try {
  const durations = [];
  for (let round = 0; round < ITERATIONS; round += 1) {
    const start = performance.now();
    const result = spawnSync(process.execPath, [SCRIPT], { input: PAYLOAD, env, cwd: home, encoding: 'utf8' });
    const elapsed = performance.now() - start;
    if (result.status !== 0) {
      console.error(result.stderr || `hook exited with status ${result.status}`);
      process.exit(1);
    }
    if (!String(result.stdout).includes('hookSpecificOutput')) {
      console.error('hook output is missing hookSpecificOutput');
      process.exit(1);
    }
    durations.push(elapsed);
  }
  durations.sort((a, b) => a - b);
  const pick = (ratio) => durations[Math.min(durations.length - 1, Math.floor(ratio * durations.length))];
  const p50 = pick(0.5);
  const p95 = pick(0.95);
  console.log(
    `hook cold start ${ITERATIONS} runs: p50=${p50.toFixed(1)}ms p95=${p95.toFixed(1)}ms budget=${BUDGET_MS}ms`,
  );
  if (p95 > BUDGET_MS) {
    console.error(`budget exceeded: p95 ${p95.toFixed(1)}ms > ${BUDGET_MS}ms`);
    process.exit(1);
  }
} finally {
  rmSync(home, { recursive: true, force: true });
}
