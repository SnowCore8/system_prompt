#!/usr/bin/env node
/**
 * Synchronize the versions of the release manifests and package-lock; does not modify CHANGELOG, and does not commit or tag.
 */
import { readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const REPO = join(dirname(fileURLToPath(import.meta.url)), '..');
const version = process.argv[2];
if (!version || !/^\d+\.\d+\.\d+$/.test(version)) {
  console.error('Usage: node scripts/bump-version.mjs <major.minor.patch>');
  process.exit(2);
}

const targets = JSON.parse(readFileSync(join(REPO, 'scripts', 'version-manifests.json'), 'utf8')).versionFiles;

for (const relative of targets) {
  const path = join(REPO, relative);
  const data = JSON.parse(readFileSync(path, 'utf8'));
  data.version = version;
  if (relative === 'package-lock.json') {
    if (data.packages?.['']) {
      data.packages[''].version = version;
    }
  }
  writeFileSync(path, `${JSON.stringify(data, null, 2)}\n`);
  console.log(`${relative}: ${version}`);
}
