/** 定位包根：仓库、DSH bundle 与独立 npm 包中 src/ 到 resources 的层级不同。 */
import { existsSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url));

export function findPackageRoot(needs, origin = HERE) {
  const candidates = [join(origin, '..'), join(origin, '..', '..')];
  for (const base of candidates) {
    if (needs.every((rel) => existsSync(join(base, rel)))) return base;
  }
  return candidates[1];
}
