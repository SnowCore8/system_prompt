#!/usr/bin/env node
import { readdirSync, readFileSync, statSync } from 'node:fs';
import { basename, dirname, isAbsolute, join, relative, resolve, sep } from 'node:path';
import process from 'node:process';

const NAME_PATTERN = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;
const LINK_PATTERN = /\[[^\]]*\]\(([^)\s]+)(?:\s+["'][^)]*["'])?\)/g;
const SECTION_PATTERNS = [
  ['输入要求', /^## (?:输入要求|Input Requirements?|Inputs)$/im],
  ['执行步骤', /^## (?:执行步骤|Execution Steps?|Workflow|Main workflow)$/im],
  ['输出格式', /^## (?:输出格式|Output Format)$/im],
  ['边界与错误处理', /^## (?:边界与错误处理|Edge Cases.*|Failure Handling)$/im],
];
const ALLOWED_ROOT_ENTRIES = new Set(['SKILL.md', 'references', 'scripts', 'assets']);
const FORBIDDEN_NAMES = new Set(['.env', '.DS_Store']);
const FORBIDDEN_DIRS = new Set(['__pycache__', 'node_modules']);
const CODE_EXTENSIONS = new Set(['.js', '.mjs', '.cjs', '.ts', '.py', '.sh']);
const MARKDOWN_EXTENSIONS = new Set(['.md', '.markdown']);
const TODO_PATTERN = /\b(?:TODO|FIXME)(?:\([^)]*\))?:\s*/i;

function parseArgs(argv) {
  const paths = [];
  let json = false;
  let strict = false;
  for (const arg of argv) {
    if (arg === '--json') json = true;
    else if (arg === '--strict') strict = true;
    else if (arg === '-h' || arg === '--help') {
      return { help: true, paths, json, strict };
    } else if (arg.startsWith('-')) {
      throw new Error(`未知选项: ${arg}`);
    } else paths.push(arg);
  }
  return { help: false, paths, json, strict };
}

function usage() {
  return '用法: node scripts/audit-skill.mjs <skill-dir|SKILL.md> [...] [--json] [--strict]';
}

function unquote(value) {
  const text = value.trim();
  if (
    text.length >= 2 &&
    ((text.startsWith('"') && text.endsWith('"')) || (text.startsWith("'") && text.endsWith("'")))
  ) {
    return text.slice(1, -1);
  }
  return text;
}

function parseFrontmatter(text) {
  const match = /^---\r?\n([\s\S]*?)\r?\n---(?:\r?\n|$)/.exec(text);
  if (!match) return { error: '缺少合法的 YAML frontmatter', fields: {}, body: text };
  const fields = {};
  for (const line of match[1].split(/\r?\n/)) {
    if (!line.trim() || line.trimStart().startsWith('#')) continue;
    const entry = /^([A-Za-z0-9_-]+):\s*(.*)$/.exec(line);
    if (!entry) return { error: `frontmatter 行格式无效: ${line}`, fields, body: '' };
    fields[entry[1]] = unquote(entry[2]);
  }
  return { error: null, fields, body: text.slice(match[0].length) };
}

function collectFiles(root) {
  const files = [];
  const walk = (dir) => {
    for (const entry of readdirSync(dir, { withFileTypes: true })) {
      const full = join(dir, entry.name);
      if (entry.isSymbolicLink()) {
        files.push({ path: full, directory: false, name: entry.name, symlink: true });
      } else if (entry.isDirectory()) {
        const empty = readdirSync(full).length === 0;
        files.push({ path: full, directory: true, name: entry.name, empty });
        walk(full);
      } else {
        files.push({ path: full, directory: false, name: entry.name });
      }
    }
  };
  walk(root);
  return files;
}

function isFile(path) {
  try {
    return statSync(path).isFile();
  } catch {
    return false;
  }
}

function isDirectory(path) {
  try {
    return statSync(path).isDirectory();
  } catch {
    return false;
  }
}

function toPosix(path) {
  return path.split(sep).join('/');
}

function add(result, level, message) {
  result[level === 'error' ? 'errors' : 'warnings'].push(message);
}

function checkLinks(text, baseDir, root, result, label = '') {
  const targets = new Set();
  for (const match of text.matchAll(LINK_PATTERN)) {
    const raw = match[1].replace(/^<|>$/g, '');
    if (/^(?:https?:|mailto:|data:|#)/i.test(raw)) continue;
    const withoutAnchor = raw.split('#')[0];
    if (!withoutAnchor) continue;
    const resolved = resolve(baseDir, withoutAnchor);
    const rel = toPosix(relative(root, resolved));
    targets.add(rel);
    const prefix = label ? `${label}: ` : '';
    if (rel.startsWith('..') || isAbsolute(rel)) {
      add(result, 'warning', `${prefix}链接指向 skill 目录之外: ${raw}`);
    }
    if (!isFile(resolved)) {
      add(result, 'error', `${prefix}链接目标不存在: ${raw}`);
    }
  }
  return targets;
}

function stripMarkdownCode(text) {
  const lines = [];
  let fence = null;
  for (const line of text.split(/\r?\n/)) {
    const trimmed = line.trimStart();
    if (fence) {
      const match = /^(`{3,}|~{3,})[ \t]*$/.exec(trimmed);
      if (match && match[1][0] === fence[0] && match[1].length >= fence.length) fence = null;
      continue;
    }
    const match = /^(`{3,}|~{3,})/.exec(trimmed);
    if (match) {
      fence = match[1];
      continue;
    }
    lines.push(line);
  }
  return lines.join('\n').replace(/`[^`\n]*`/g, '');
}

function auditSkill(input, options) {
  const result = {
    path: resolve(input),
    name: '',
    ok: false,
    errors: [],
    warnings: [],
    stats: { lines: 0, descriptionLength: 0, references: 0, scripts: 0 },
  };
  let root = resolve(input);
  if (isFile(root) && basename(root) === 'SKILL.md') root = dirname(root);
  if (!isDirectory(root)) {
    add(result, 'error', '路径不存在或不是目录');
    return result;
  }
  result.path = root;
  const skillFile = join(root, 'SKILL.md');
  if (!isFile(skillFile)) {
    add(result, 'error', '缺少 SKILL.md');
    return result;
  }

  const text = readFileSync(skillFile, 'utf8');
  result.stats.lines = text.replace(/\r\n?/g, '\n').replace(/\n$/, '').split('\n').length;
  const parsed = parseFrontmatter(text);
  if (parsed.error) {
    add(result, 'error', `SKILL.md: ${parsed.error}`);
    return result;
  }
  const { fields, body } = parsed;
  result.name = fields.name || '';
  const description = fields.description || '';
  result.stats.descriptionLength = description.length;

  const extraFields = Object.keys(fields).filter((key) => key !== 'name' && key !== 'description');
  if (extraFields.length > 0) {
    add(result, 'warning', `frontmatter 含非必需字段: ${extraFields.join(', ')}`);
  }
  if (!fields.name) {
    add(result, 'error', '缺少 name');
  } else {
    if (!NAME_PATTERN.test(fields.name) || fields.name.length > 64) {
      add(result, 'error', `name 不符合小写字母、数字与连字符约束: ${fields.name}`);
    }
    if (fields.name !== basename(root)) {
      add(result, 'error', `name 与目录名不一致: ${fields.name} != ${basename(root)}`);
    }
  }
  if (!description) {
    add(result, 'error', '缺少 description');
  } else {
    if (description.length > 1024) add(result, 'error', 'description 超过 1024 字符');
    if (description.length < 50) add(result, 'warning', 'description 少于推荐的 50 字符');
    if (description.length > 300) add(result, 'warning', 'description 超过推荐的 300 字符');
  }
  if (!body.trim()) {
    add(result, 'error', 'SKILL.md 正文为空');
  }
  for (const [label, pattern] of SECTION_PATTERNS) {
    if (!pattern.test(body)) add(result, 'warning', `缺少章节: ${label}`);
  }
  if (result.stats.lines > 500) add(result, 'warning', 'SKILL.md 超过 500 行');

  const linkTargets = checkLinks(body, root, root, result);

  const files = collectFiles(root);
  const referenceFiles = files
    .filter(
      (item) =>
        !item.directory &&
        !item.symlink &&
        toPosix(relative(root, item.path)).startsWith('references/') &&
        item.name.endsWith('.md'),
    )
    .map((item) => toPosix(relative(root, item.path)));
  result.stats.references = referenceFiles.length;
  for (const ref of referenceFiles) {
    if (!linkTargets.has(ref)) add(result, 'warning', `references 文件未被 SKILL.md 链接: ${ref}`);
    const refPath = join(root, ref);
    checkLinks(readFileSync(refPath, 'utf8'), dirname(refPath), root, result, ref);
  }

  const scriptFiles = files.filter(
    (item) => !item.directory && !item.symlink && toPosix(relative(root, item.path)).startsWith('scripts/'),
  );
  result.stats.scripts = scriptFiles.length;
  for (const script of scriptFiles) {
    const rel = toPosix(relative(root, script.path));
    if (statSync(script.path).size === 0) add(result, 'error', `脚本为空: ${rel}`);
    if (process.platform !== 'win32') {
      try {
        if ((statSync(script.path).mode & 0o111) === 0) add(result, 'warning', `脚本不可执行: ${rel}`);
      } catch {
        // 文件在检查期间消失时交给其他检查报告。
      }
    }
  }

  for (const entry of readdirSync(root, { withFileTypes: true })) {
    if (!ALLOWED_ROOT_ENTRIES.has(entry.name)) {
      add(result, 'error', `skill 根目录含无关${entry.isDirectory() ? '目录' : '文件'}: ${entry.name}`);
    }
  }
  for (const item of files) {
    if (item.symlink) {
      add(result, 'error', `不允许的软链: ${toPosix(relative(root, item.path))}`);
      continue;
    }
    if (item.directory && item.empty) {
      add(result, 'error', `存在空目录: ${toPosix(relative(root, item.path))}`);
    }
    if (FORBIDDEN_NAMES.has(item.name))
      add(result, 'error', `不允许的敏感或临时文件: ${toPosix(relative(root, item.path))}`);
    if (item.directory && FORBIDDEN_DIRS.has(item.name))
      add(result, 'error', `不允许的目录: ${toPosix(relative(root, item.path))}`);
    const ext = item.directory ? '' : item.name.slice(item.name.lastIndexOf('.'));
    if (!item.directory && (CODE_EXTENSIONS.has(ext) || MARKDOWN_EXTENSIONS.has(ext))) {
      const content = readFileSync(item.path, 'utf8');
      const scanned = MARKDOWN_EXTENSIONS.has(ext) ? stripMarkdownCode(content) : content;
      if (TODO_PATTERN.test(scanned)) {
        add(result, 'warning', `存在未完成的 TODO/FIXME 标记: ${toPosix(relative(root, item.path))}`);
      }
    }
  }

  result.ok = result.errors.length === 0 && (!options.strict || result.warnings.length === 0);
  return result;
}

function main() {
  let options;
  try {
    options = parseArgs(process.argv.slice(2));
  } catch (error) {
    console.error(error.message);
    console.error(usage());
    process.exitCode = 2;
    return;
  }
  if (options.help) {
    console.log(usage());
    return;
  }
  if (options.paths.length === 0) {
    console.error(usage());
    process.exitCode = 2;
    return;
  }

  const results = options.paths.map((path) => auditSkill(path, options));
  const summary = {
    skills: results.length,
    errors: results.reduce((sum, item) => sum + item.errors.length, 0),
    warnings: results.reduce((sum, item) => sum + item.warnings.length, 0),
    passed: results.filter((item) => item.ok).length,
  };

  if (options.json) {
    console.log(JSON.stringify({ strict: options.strict, summary, skills: results }, null, 2));
  } else {
    for (const item of results) {
      console.log(`${item.ok ? 'PASS' : 'FAIL'} ${item.path} (${item.stats.lines} 行)`);
      for (const message of item.errors) console.log(`  ERROR ${message}`);
      for (const message of item.warnings) console.log(`  WARN  ${message}`);
    }
    console.log(
      `汇总: ${summary.skills} 个 skill，${summary.passed} 个通过，${summary.errors} 个错误，${summary.warnings} 个警告${options.strict ? '（strict）' : ''}`,
    );
  }
  process.exitCode = summary.errors > 0 || (options.strict && summary.warnings > 0) ? 1 : 0;
}

main();
