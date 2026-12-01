/** 加载全局用户约束并建立条款索引。 */
import { readFileSync } from 'node:fs';
import { join } from 'node:path';

import { findPackageRoot } from './root.mjs';

export const RULES_PATH = join(
  findPackageRoot(['rules/global-user-constraints.md']),
  'rules',
  'global-user-constraints.md',
);

export function loadCharter() {
  try {
    return readFileSync(RULES_PATH, 'utf8');
  } catch {
    return null;
  }
}

export function clauses() {
  const text = loadCharter();
  if (!text) return [];
  const bullet = /^- ([A-Z]{2,4})-(\d+) (.+)$/;
  const article = /^#### 第 ([A-Z]{2,4})-(\d+) 条（(.+)）$/;
  const out = [];
  let current = null;
  for (const line of text.split('\n')) {
    const match = article.exec(line) || bullet.exec(line);
    if (match) {
      current = { id: `${match[1]}-${match[2]}`, title: match[3], body: [] };
      out.push(current);
    } else if (current && /^(#|-)/.test(line)) {
      current = null;
    } else if (current && line.trim()) {
      current.body.push(line.trim());
    }
  }
  return out;
}
