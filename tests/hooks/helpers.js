/**
 * Common helpers for hook tests: temporary sandbox, subprocess execution, and output parsing.
 */

import { spawn } from 'node:child_process';
import { mkdirSync, mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url));

export const REPO = join(HERE, '..', '..');
export const PLUGIN = join(REPO, 'plugin');
export const SCRIPTS = join(PLUGIN, 'shared', 'scripts');
export const CONSTRAINTS_HOOK = join(SCRIPTS, 'inject-constraints.js');
export const CLOCK_HOOK = join(SCRIPTS, 'inject-clock.js');
export const HOOKS_QODER = join(PLUGIN, 'plugins', 'qoder', 'hooks', 'hooks.json');
export const MANIFEST_QODER = join(PLUGIN, 'plugins', 'qoder', '.qoder-plugin', 'plugin.json');

// Host variables that must be isolated in the subprocess environment, so Qoder configuration on the test machine does not affect the assertions
const ISOLATED_ENVS = [
  'QODER_PLUGIN_ROOT',
  'QODER_PLUGIN_DATA',
  'CLAUDE_PLUGIN_ROOT',
  'CLAUDE_PLUGIN_DATA',
  'QODERCN_CONFIG_DIR',
  'QODER_CONFIG_DIR',
  'TZ',
];

/**
 * Create an isolated temporary sandbox: HOME and the Qoder configuration root both point to the temporary directory.
 *
 * @returns {{ dir: string, config: string, env: (extra?: Record<string, string>) => Record<string, string | undefined> }}
 */
export function makeSandbox() {
  const dir = mkdtempSync(join(tmpdir(), 'hooks-test-'));
  const config = join(dir, 'config');
  mkdirSync(config, { recursive: true });

  const baseEnv = { ...process.env, HOME: dir, USERPROFILE: dir };
  for (const name of ISOLATED_ENVS) {
    delete baseEnv[name];
  }
  baseEnv.QODERCN_CONFIG_DIR = config;
  baseEnv.QODER_CONFIG_DIR = config;

  return {
    dir,
    config,
    env(extra = {}) {
      return { ...baseEnv, ...extra };
    },
  };
}

/**
 * Remove the sandbox directory.
 *
 * @param {{ dir: string }} box
 */
export function cleanup(box) {
  rmSync(box.dir, { recursive: true, force: true });
}

/**
 * Run a hook script as a subprocess and collect its output.
 *
 * @param {string} script
 * @param {unknown} payload
 * @param {{ env?: Record<string, string | undefined>, args?: string[], raw?: boolean }} [options]
 * @returns {Promise<{ code: number | null, stdout: string, stderr: string }>}
 */
export function runHook(script, payload, { env = process.env, args = [], raw = false } = {}) {
  return new Promise((resolve) => {
    const child = spawn(process.execPath, [script, ...args], {
      env,
      stdio: ['pipe', 'pipe', 'pipe'],
    });

    let stdout = '';
    let stderr = '';
    child.stdout.setEncoding('utf8');
    child.stderr.setEncoding('utf8');
    child.stdout.on('data', (chunk) => {
      stdout += chunk;
    });
    child.stderr.on('data', (chunk) => {
      stderr += chunk;
    });
    child.on('close', (code) => {
      resolve({ code, stdout, stderr });
    });

    child.stdin.end(raw ? String(payload) : JSON.stringify(payload));
  });
}

/**
 * Parse additionalContext from the hook output.
 *
 * @param {string} stdout
 * @returns {string}
 */
export function contextOf(stdout) {
  return JSON.parse(stdout).hookSpecificOutput.additionalContext;
}
