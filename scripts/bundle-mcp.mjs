#!/usr/bin/env node
/** 把 MCP 服务器打成单文件，使插件包内置运行时依赖；产物不读取 node_modules。 */
import { mkdirSync, realpathSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

import { build } from 'esbuild';

const REPO = join(dirname(fileURLToPath(import.meta.url)), '..');

export async function bundleMcp(outfile, { root = REPO } = {}) {
  mkdirSync(dirname(outfile), { recursive: true });
  await build({
    entryPoints: [join(root, 'mcp', 'server.mjs')],
    outfile,
    bundle: true,
    platform: 'node',
    format: 'esm',
    target: 'node22',
    legalComments: 'eof',
    logLevel: 'warning',
  });
  return outfile;
}

export async function main(argv = process.argv.slice(2), { error = console.error } = {}) {
  const outfile = argv[0];
  if (!outfile) {
    error('用法: node scripts/bundle-mcp.mjs <输出文件>');
    return 2;
  }
  await bundleMcp(resolve(outfile));
  return 0;
}

export function isMain(metaUrl) {
  try {
    return realpathSync(process.argv[1]) === realpathSync(fileURLToPath(metaUrl));
  } catch {
    return false;
  }
}

if (isMain(import.meta.url)) {
  process.exitCode = await main();
}
