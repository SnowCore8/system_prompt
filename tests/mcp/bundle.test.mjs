import assert from 'node:assert/strict';
import { spawn } from 'node:child_process';
import { copyFileSync, mkdtempSync, readFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join } from 'node:path';
import test from 'node:test';
import { fileURLToPath } from 'node:url';

import { bundleMcp, main } from '../../scripts/bundle-mcp.mjs';

const REPO = join(dirname(fileURLToPath(import.meta.url)), '..', '..');
const VERSION = JSON.parse(readFileSync(join(REPO, 'mcp', 'package.json'), 'utf8')).version;

function rpcCall(child, request) {
  return new Promise((resolve, reject) => {
    const onLine = (chunk) => {
      for (const line of chunk.toString().split('\n')) {
        if (!line.trim()) continue;
        try {
          const message = JSON.parse(line);
          if (message.id === request.id) {
            child.stdout.off('data', onLine);
            resolve(message);
          }
        } catch {
          // 忽略非 JSON 输出
        }
      }
    };
    child.stdout.on('data', onLine);
    child.stdin.write(`${JSON.stringify(request)}\n`);
    child.on('exit', (code) => reject(new Error(`server exited early: ${code}`)));
  });
}

test('单文件服务器可独立握手并调用工具', async (t) => {
  const dir = mkdtempSync(join(tmpdir(), 'mcp-bundle-'));
  t.after(() => rmSync(dir, { recursive: true, force: true }));
  copyFileSync(join(REPO, 'mcp', 'package.json'), join(dir, 'package.json'));
  const outfile = join(dir, 'se-mcp.mjs');
  await bundleMcp(outfile);

  const child = spawn(process.execPath, [outfile], { stdio: ['pipe', 'pipe', 'pipe'] });
  const exited = new Promise((resolve) => child.on('exit', (code) => resolve(code)));
  t.after(async () => {
    child.stdin.end();
    await Promise.race([exited, new Promise((resolve) => setTimeout(resolve, 5000))]);
    if (child.exitCode === null) child.kill();
  });

  const init = await rpcCall(child, {
    jsonrpc: '2.0',
    id: 1,
    method: 'initialize',
    params: { protocolVersion: '2025-03-26', capabilities: {}, clientInfo: { name: 'bundle', version: '0' } },
  });
  assert.equal(init.result.serverInfo.name, 'se-governance');
  assert.equal(init.result.serverInfo.version, VERSION);

  const list = await rpcCall(child, { jsonrpc: '2.0', id: 2, method: 'tools/list', params: {} });
  assert.equal(list.result.tools.length, 9);

  const risk = await rpcCall(child, {
    jsonrpc: '2.0',
    id: 3,
    method: 'tools/call',
    params: { name: 'risk_classify', arguments: { production: true } },
  });
  assert.ok(JSON.stringify(risk.result).includes('R2'));
});

test('命令行用法与产物生成', async (t) => {
  let message = '';
  assert.equal(
    await main([], {
      error: (text) => {
        message += text;
      },
    }),
    2,
  );
  assert.match(message, /用法/);

  const dir = mkdtempSync(join(tmpdir(), 'mcp-bundle-'));
  t.after(() => rmSync(dir, { recursive: true, force: true }));
  const outfile = join(dir, 'cli.mjs');
  assert.equal(await main([outfile]), 0);
  assert.ok(readFileSync(outfile, 'utf8').length > 1000);
});
