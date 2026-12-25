#!/usr/bin/env bash
# 全量校验：Markdown、skill、hook 与 DSH 测试、JS lint/格式与覆盖率、shellcheck、ruff、JSON、敏感文件、零软链与组装、两端包清单及资源校验。
# 故意不加 -e：要累积全部失败项后统一非零退出，而不是首错即停。
set -uo pipefail

SCRIPT_SOURCE="${BASH_SOURCE[0]}"
while [ -L "$SCRIPT_SOURCE" ]; do
  SCRIPT_DIR="$(cd -P "$(dirname "$SCRIPT_SOURCE")" >/dev/null 2>&1 && pwd)"
  SCRIPT_SOURCE="$(readlink "$SCRIPT_SOURCE")"
  case "$SCRIPT_SOURCE" in
    /*) ;;
    *) SCRIPT_SOURCE="$SCRIPT_DIR/$SCRIPT_SOURCE" ;;
  esac
done
REPO_ROOT="$(cd -P "$(dirname "$SCRIPT_SOURCE")/.." >/dev/null 2>&1 && pwd)"
cd "$REPO_ROOT" || exit 2

MDCHECK_DIR="scripts/mdcheck"
failures=0
skips=0

fail() {
  printf '失败: %s\n' "$*" >&2
  failures=$((failures + 1))
}

skip() {
  skips=$((skips + 1))
  printf '跳过: %s\n' "$*" >&2
}

check_rules_entry() {
  local platform="$1" file="$2" snippet lines expected actual body
  snippet="scripts/rules-front-matter/$platform.yml"
  lines="$(wc -l < "$snippet" | tr -d '[:space:]')"
  expected="$(cat "$snippet")"
  actual="$(head -n "$lines" "$file")"
  if [ "$actual" != "$expected" ]; then
    fail "$file 缺少 $platform front matter"
  fi
  expected="$(cat plugin/rules/global-agent-behavior-constraints.md)"
  body="$(tail -n +$((lines + 1)) "$file")"
  if [ "$body" != "$expected" ]; then
    fail "$file 正文与 plugin/rules/global-agent-behavior-constraints.md 不一致"
  fi
}

check_rules_body() {
  local file="$1" expected actual
  expected="$(cat plugin/rules/global-agent-behavior-constraints.md)"
  actual="$(cat "$file")"
  if [ "$actual" != "$expected" ]; then
    fail "$file 应为无头正文且与 plugin/rules/global-agent-behavior-constraints.md 一致"
  fi
}

command -v python3 >/dev/null 2>&1 || {
  echo "未找到 python3" >&2
  exit 2
}
command -v node >/dev/null 2>&1 || {
  echo "未找到 node" >&2
  exit 2
}
command -v npm >/dev/null 2>&1 || {
  echo "未找到 npm" >&2
  exit 2
}
if [ ! -x node_modules/.bin/biome ] || [ ! -x node_modules/.bin/c8 ]; then
  echo "缺少 JS 开发依赖，先运行 npm ci" >&2
  exit 2
fi
git rev-parse --is-inside-work-tree >/dev/null 2>&1 || {
  echo "需要在 git 仓库内运行" >&2
  exit 2
}
python3 -c 'import markdown_it' >/dev/null 2>&1 || {
  echo "缺少 markdown-it-py，先运行 python3 -m pip install -r requirements-dev.txt" >&2
  exit 2
}
python3 -m ruff --version >/dev/null 2>&1 || {
  echo "缺少 ruff，先运行 python3 -m pip install -r requirements-dev.txt" >&2
  exit 2
}
python3 -c 'import coverage' >/dev/null 2>&1 || {
  echo "缺少 coverage，先运行 python3 -m pip install -r requirements-dev.txt" >&2
  exit 2
}
python3 -m pip_audit --version >/dev/null 2>&1 || {
  echo "缺少 pip-audit，先运行 python3 -m pip install -r requirements-dev.txt" >&2
  exit 2
}

echo "== 常驻约束体积 =="
constraints_file="plugin/rules/global-agent-behavior-constraints.md"
constraints_limit=131072
if [ ! -f "$constraints_file" ]; then
  fail "缺少常驻约束正文: $constraints_file"
else
  constraints_bytes="$(wc -c < "$constraints_file" | tr -d '[:space:]')"
  if [ -z "$constraints_bytes" ]; then
    fail "无法统计常驻约束正文大小: $constraints_file"
  elif [ "$constraints_bytes" -gt "$constraints_limit" ]; then
    fail "$constraints_file: ${constraints_bytes} 字节，超过 128 KiB 硬上限，按主题提取到对应 skill 的 references"
  else
    echo "$constraints_file: ${constraints_bytes} 字节"
  fi
fi

echo "== Markdown 格式 =="
while IFS= read -r -d '' file; do
  if ! output="$(python3 "$MDCHECK_DIR/check.py" --strict "$file" 2>&1)"; then
    printf '%s\n' "$output"
    fail "$file"
  fi
done < <(git ls-files --cached --others --exclude-standard -z '*.md')

echo "== skill 测试 =="
python3 -B -m unittest discover -s tests/skill -p 'test_*.py' || fail "skill 测试"

echo "== JS lint 与格式 =="
npm run --silent check:js || fail "JS lint 与格式"

echo "== JS 测试与覆盖率 =="
npm run --silent coverage:js || fail "JS 测试与覆盖率"
rm -rf coverage

echo "== shellcheck =="
if command -v shellcheck >/dev/null 2>&1; then
  shellcheck scripts/dist.sh scripts/check.sh scripts/assemble.sh scripts/materialize.sh scripts/install-local.sh || fail "shellcheck"
else
  skip "未安装 shellcheck"
fi

echo "== Python lint =="
python3 -m ruff check . || fail "ruff"

echo "== 依赖审计 =="
audit_cache="$(mktemp -d)"
python3 -m pip_audit --cache-dir "$audit_cache" -r requirements-dev.txt || fail "pip-audit"
rm -rf "$audit_cache"

echo "== 覆盖率 =="
cov_cfg="$(mktemp)"
printf '[run]\nbranch = true\nparallel = true\nsource = %s/scripts/mdcheck\ndata_file = %s/.coverage\ndisable_warnings = no-data-collected\n' \
  "$REPO_ROOT" "$REPO_ROOT" > "$cov_cfg"
COVERAGE_PROCESS_START="$cov_cfg" python3 -B -m coverage run --rcfile="$cov_cfg" -m unittest discover -s tests/mdcheck -p 'test_*.py' || fail "覆盖率 mdcheck 测试"
python3 -m coverage combine --rcfile="$cov_cfg" >/dev/null 2>&1 || fail "覆盖率合并"
python3 -m coverage report --rcfile="$cov_cfg" --fail-under=90 || fail "覆盖率低于 90%"
rm -f "$cov_cfg" .coverage .coverage.*

echo "== JSON =="
while IFS= read -r -d '' file; do
  python3 -m json.tool "$file" >/dev/null 2>&1 || fail "JSON 无效: $file"
done < <(git ls-files --cached --others --exclude-standard -z '*.json')

echo "== 敏感文件 =="
for ignored in .env .env.local .env.production .env.development .env.test \
  .qoder/settings.local.json; do
  git check-ignore -q --no-index "$ignored" || fail "未忽略敏感路径: $ignored"
done
if git grep -n -I -E '-----BEGIN (RSA |EC |OPENSSH |PGP )?PRIVATE KEY-----' -- \
  '*.py' '*.sh' '*.json' '*.yml' '*.yaml' '*.mjs' '*.js' '*.md' '*.txt' >/dev/null 2>&1; then
  fail "疑似私钥内容已入库"
fi
sensitive_tracked="$(git ls-files | grep -E '(^|/)\.env($|\.)|(^|/)(credentials|secret)\.[^/]+$|\.(pem|key|p12|pfx|sql|sqlite|sqlite3|db|dump)$|\.secret$' | grep -vE '(^|/)\.env\.example$' || true)"
if [ -n "$sensitive_tracked" ]; then
  printf '%s\n' "$sensitive_tracked" >&2
  fail "版本库跟踪了敏感文件"
fi

echo "== 软链 =="
tracked_links="$(git ls-files -s | awk '$1=="120000"{print $4}')"
if [ -n "$tracked_links" ]; then
  printf '%s\n' "$tracked_links" >&2
  fail "版本库仍跟踪软链；入口应由 scripts/assemble.sh 与 scripts/materialize.sh 组装"
fi

echo "== 组装 =="
bash scripts/assemble.sh --check || fail "开发组装校验"
[ -f plugin/rules/global-agent-behavior-constraints.md ] || fail "缺少约束正文 plugin/rules/global-agent-behavior-constraints.md"
[ -s AGENTS.md ] || fail "缺少智能体项目指令 AGENTS.md"
if [ -L AGENTS.md ]; then
  fail "AGENTS.md 应为真实文件，不得软链"
fi
[ -f CONTRIBUTING.md ] || fail "缺少人类贡献约定 CONTRIBUTING.md"
echo "== 插件清单 =="
staged="$(mktemp -d)"
trap 'rm -rf "$staged"' EXIT
if ! bash scripts/materialize.sh qoder "$staged/qoder" >/dev/null; then
  fail "组装 Qoder 包"
fi
if ! bash scripts/materialize.sh dsh "$staged/dsh" >/dev/null; then
  fail "组装 DSH 包"
fi
check_rules_entry qoder "$staged/qoder/rules/global-agent-behavior-constraints.md"
check_rules_body "$staged/dsh/rules/global-agent-behavior-constraints.md"
if ! python3 - "$REPO_ROOT" "$staged/qoder" "$staged/dsh" <<'PY'
import json, re, sys
from xml.etree import ElementTree
from pathlib import Path

root = Path(sys.argv[1])
plugin_root = root / "plugin"
qdir = Path(sys.argv[2])
dsh_dir = Path(sys.argv[3])
problems = []
qoder = json.loads((qdir / ".qoder-plugin/plugin.json").read_text(encoding="utf-8"))
dsh = json.loads((plugin_root / "package.json").read_text(encoding="utf-8"))
npmq = json.loads((plugin_root / "npm/qoder/package.json").read_text(encoding="utf-8"))
versions = {
    "qoder": qoder.get("version"),
    "dsh": dsh.get("version"),
    "npm-qoder": npmq.get("version"),
}
version_files = json.loads(
    (root / "scripts/version-manifests.json").read_text(encoding="utf-8")
)["versionFiles"]
for relative in version_files:
    data = json.loads((root / relative).read_text(encoding="utf-8"))
    versions[f"manifest:{relative}"] = data.get("version")
    if relative == "package-lock.json":
        lock_root = (data.get("packages") or {}).get("") or {}
        versions["manifest:package-lock-root"] = lock_root.get("version")
for name, version in versions.items():
    if not re.fullmatch(r"\d+\.\d+\.\d+", str(version or "")):
        problems.append(f"{name} manifest 版本不是 X.Y.Z")
if len(set(versions.values())) != 1:
    problems.append(f"发布包版本不一致: {versions}")
for path in qdir.rglob("*"):
    if path.is_symlink():
        problems.append(f"Qoder 包包含软链: {path.relative_to(qdir)}")
if not (qdir / str(qoder.get("hooks", ""))).is_file():
    problems.append("Qoder 插件的 hooks 路径不存在")
if not (qdir / str(qoder.get("skills", ""))).is_dir():
    problems.append("Qoder 插件的 skills 路径不存在")
if not (qdir / "rules" / "global-agent-behavior-constraints.md").is_file():
    problems.append("Qoder 包缺少 rules/global-agent-behavior-constraints.md")
if qoder.get("rules") != "./rules/":
    problems.append("Qoder 插件未声明 rules 组件")
description_zh = qoder.get("descriptionZh")
if not isinstance(description_zh, str) or not description_zh.strip():
    problems.append("Qoder 插件缺少 descriptionZh")
if not isinstance(qoder.get("category"), str) or not qoder["category"].strip():
    problems.append("Qoder 插件缺少 category")
tags = qoder.get("tags")
if not isinstance(tags, list) or not tags or any(not isinstance(tag, str) or not tag.strip() for tag in tags):
    problems.append("Qoder 插件 tags 无效")
logo = qoder.get("logo")
logo_path = qdir / str(logo or "")
if not isinstance(logo, str) or not logo.startswith("./") or ".." in logo.split("/") or not logo_path.is_file():
    problems.append("Qoder 插件 logo 路径不存在")
elif logo_path.is_file():
    try:
        ElementTree.fromstring(logo_path.read_text(encoding="utf-8"))
    except ElementTree.ParseError as error:
        problems.append(f"Qoder 插件 logo 不是合法 XML: {error}")
    for marker in ("<script", "<text", "<foreignObject", "<style", "<image", " onload="):
        if marker in logo_path.read_text(encoding="utf-8"):
            problems.append(f"Qoder 插件 logo 含不允许的 {marker}")
def hook_commands(node):
    if isinstance(node, dict):
        for key, value in node.items():
            if key in ("command", "args"):
                items = value if isinstance(value, list) else [value]
                for item in items:
                    if isinstance(item, str):
                        yield item
            else:
                yield from hook_commands(value)
    elif isinstance(node, list):
        for item in node:
            yield from hook_commands(item)


hooks_path = qdir / str(qoder.get("hooks", ""))
if hooks_path.is_file():
    try:
        hooks_data = json.loads(hooks_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        hooks_data = None
    refs = {
        ref
        for command in hook_commands(hooks_data)
        for ref in re.findall(r'\$\{QODER_PLUGIN_ROOT\}/([^"\s]+)', command)
    }
    for ref in sorted(refs):
        if ".." in ref.split("/") or not (qdir / ref).is_file():
            problems.append(f"Qoder 钩子引用的文件不存在: {ref}")
for command_name, command in (qoder.get("commands") or {}).items():
    source = command.get("source") if isinstance(command, dict) else None
    if not source or not (qdir / str(source)).is_file():
        problems.append(f"Qoder 命令 {command_name} 的 source 路径不存在")
if not (qdir / "scripts").is_dir():
    problems.append("Qoder 包缺少 scripts/")
if list((qdir / "scripts").glob("test_*")):
    problems.append("Qoder 包包含开发测试")
bundle = (dsh.get("dsh") or {}).get("bundle") or {}
patch_path = bundle.get("patch")
if not patch_path or not (plugin_root / patch_path).is_file():
    problems.append("DSH bundle 的 patch 路径不存在")
if not (plugin_root / str(dsh.get("main", ""))).is_file():
    problems.append("DSH bundle 的 main 入口不存在")
exports = dsh.get("exports") or {}
if exports.get(".") != "./plugins/dsh/src/index.js":
    problems.append("DSH bundle exports['.'] 未指向入口")
if exports.get("./icon") != "./icon.svg":
    problems.append("DSH bundle 缺少 ./icon 导出")
if exports.get("./locale/*.json") != "./locale/*.json":
    problems.append("DSH bundle 缺少 ./locale/*.json 导出")
for required in ("plugins/dsh", "locale", "docs/DETAIL.md", "docs/DETAIL.zh.md", "docs/preview.svg", "icon.svg"):
    if required not in (dsh.get("files") or []):
        problems.append(f"DSH bundle files 未包含 {required}")
svg_limits = {"icon.svg": (36, 256 * 1024), "docs/preview.svg": (640, 5 * 1024 * 1024)}
for relative, (width, limit) in svg_limits.items():
    asset = plugin_root / relative
    if not asset.is_file():
        problems.append(f"DSH bundle 缺少 {relative}")
        continue
    if asset.stat().st_size > limit:
        problems.append(f"DSH bundle {relative} 超过 {limit} 字节")
    svg = asset.read_text(encoding="utf-8")
    try:
        ElementTree.fromstring(svg)
    except ElementTree.ParseError as error:
        problems.append(f"DSH bundle {relative} 不是合法 XML: {error}")
    if not svg.startswith(f'<svg width="{width}" '):
        problems.append(f"DSH bundle {relative} 的 width 不是 {width}")
    for marker in ("<script", "<text", "<foreignObject", "<style", "<image", " onload="):
        if marker in svg:
            problems.append(f"DSH bundle {relative} 含不允许的 {marker}")
for language, expected in (("en", "docs/DETAIL.md"), ("zh", "docs/DETAIL.zh.md")):
    locale_file = plugin_root / "locale" / f"{language}.json"
    if not locale_file.is_file():
        problems.append(f"DSH bundle 缺少 locale/{language}.json")
        continue
    try:
        meta = json.loads(locale_file.read_text(encoding="utf-8")).get("meta") or {}
    except json.JSONDecodeError as error:
        problems.append(f"DSH bundle locale/{language}.json 无效: {error}")
        continue
    for field in ("title", "description"):
        value = meta.get(field)
        if not isinstance(value, str) or not value.strip():
            problems.append(f"DSH bundle locale/{language}.json 缺少 meta.{field}")
    if meta.get("detail") != expected:
        problems.append(f"DSH bundle locale/{language}.json 的 meta.detail 不是 {expected}")
    detail = plugin_root / expected
    if not detail.is_file():
        problems.append(f"DSH bundle 缺少 {expected}")
        continue
    lines = [line for line in detail.read_text(encoding="utf-8").splitlines() if line.strip()]
    if len(lines) != 1 or not lines[0].startswith("![") or "](preview.svg)" not in lines[0]:
        problems.append(f"DSH bundle {expected} 必须是单张 preview.svg 图片行")
for relative in ("icon.svg", "locale/en.json", "locale/zh.json",
                 "docs/DETAIL.md", "docs/DETAIL.zh.md", "docs/preview.svg"):
    if not (dsh_dir / relative).is_file():
        problems.append(f"DSH 包缺少 {relative}")
if len(list((dsh_dir / "skills").glob("*/SKILL.md"))) != 17:
    problems.append("DSH 包 skill 数量不是 17")
if not (dsh_dir / "rules" / "global-agent-behavior-constraints.md").is_file():
    problems.append("DSH 包缺少 rules/global-agent-behavior-constraints.md")
for name, pkg in (("dsh", dsh), ("qoder", npmq)):
    if pkg.get("name") != f"@snowcore8/global-agent-behavior-constraints-{name}":
        problems.append(f"{name} npm 包名不一致")
    if (pkg.get("publishConfig") or {}).get("access") != "public":
        problems.append(f"{name} npm 包缺少公开 publishConfig")
for suffix in ("*.zip", "*.sha256"):
    if not any(str(item).endswith(suffix) for item in npmq.get("files") or []):
        problems.append(f"qoder npm 包 files 未包含 {suffix[2:]}")
if problems:
    sys.exit("; ".join(problems))
PY
then
  fail "插件清单"
fi
echo "== 插件校验 =="
if command -v qoderclicn >/dev/null 2>&1; then
  _qoder_validate_output=$(qoderclicn plugins validate "$staged/qoder" 2>&1)
  _qoder_validate_exit=$?
  printf '%s\n' "$_qoder_validate_output" | grep -v "Unknown field 'rules'"
  [ "$_qoder_validate_exit" -eq 0 ] || fail "插件校验"
else
  skip "未安装 qoderclicn"
fi
if [ "$failures" -ne 0 ]; then
  echo "校验失败: $failures 项（跳过 $skips 项）" >&2
  exit 1
fi
if [ "$skips" -ne 0 ]; then
  echo "全部通过（跳过 $skips 项，见上方提示）"
else
  echo "全部通过"
fi
