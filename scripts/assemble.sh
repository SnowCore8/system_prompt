#!/usr/bin/env bash
# 从 plugin/ 真源组装两端项目级入口；开发目录不提交，避免软链与复制漂移。
set -euo pipefail

usage() {
  cat <<'EOF'
用法: scripts/assemble.sh [dev|qoder|--check]

dev     生成 .dsh/skills、.qoder/rules、.qoder/skills；
        这些目录被 .gitignore 忽略，不提交。
qoder   生成 plugin/plugins/qoder 的 skills/rules/commands/scripts，供 Qoder 本地市场使用；
        生成目录被 .gitignore 忽略，不提交。
--check 在临时目录组装并校验 17 个 skill、Qoder rules 入口与零软链，不改工作区。
EOF
}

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
PLUGIN_ROOT="$REPO_ROOT/plugin"
MODE="${1:-dev}"

if [ ! -d "$PLUGIN_ROOT/skills" ] || [ ! -d "$PLUGIN_ROOT/rules" ]; then
  echo "插件侧目录无效: $PLUGIN_ROOT" >&2
  exit 1
fi

write_rules_entry() {
  local platform="$1" target="$2"
  cat "$REPO_ROOT/scripts/rules-front-matter/$platform.yml" \
    "$PLUGIN_ROOT/rules/global-agent-behavior-constraints.md" > "$target"
}

check_rules_entry() {
  local platform="$1" file="$2" snippet lines expected actual body
  snippet="$REPO_ROOT/scripts/rules-front-matter/$platform.yml"
  lines="$(wc -l < "$snippet" | tr -d '[:space:]')"
  expected="$(cat "$snippet")"
  actual="$(head -n "$lines" "$file")"
  [ "$actual" = "$expected" ] || { echo "$file 缺少 $platform front matter" >&2; exit 1; }
  expected="$(cat "$PLUGIN_ROOT/rules/global-agent-behavior-constraints.md")"
  body="$(tail -n +$((lines + 1)) "$file")"
  [ "$body" = "$expected" ] || { echo "$file 正文与 plugin/rules/global-agent-behavior-constraints.md 不一致" >&2; exit 1; }
}

assemble_into() {
  local root="$1"
  rm -rf "$root/.dsh/skills" "$root/.qoder/rules" "$root/.qoder/skills"
  mkdir -p "$root/.dsh/skills" "$root/.qoder/rules" "$root/.qoder/skills"
  cp -a "$PLUGIN_ROOT/skills/." "$root/.dsh/skills/"
  cp -a "$PLUGIN_ROOT/skills/." "$root/.qoder/skills/"
  write_rules_entry qoder "$root/.qoder/rules/global-agent-behavior-constraints.md"
}

assemble_qoder_local() {
  local pkg="$PLUGIN_ROOT/plugins/qoder"
  rm -rf "$pkg/skills" "$pkg/rules" "$pkg/commands" "$pkg/scripts"
  cp -a "$PLUGIN_ROOT/skills" "$pkg/skills"
  mkdir -p "$pkg/rules"
  write_rules_entry qoder "$pkg/rules/global-agent-behavior-constraints.md"
  cp -a "$PLUGIN_ROOT/shared/commands" "$pkg/commands"
  cp -a "$PLUGIN_ROOT/shared/scripts" "$pkg/scripts"
}

check_assembly() {
  local root="$1" expected actual dir name front
  expected="$(find "$PLUGIN_ROOT/skills" -mindepth 1 -maxdepth 1 -type d | wc -l)"
  [ "$expected" -eq 17 ] || { echo "源 skill 数量 $expected，期望 17" >&2; exit 1; }
  actual="$(find "$root/.dsh/skills" -mindepth 1 -maxdepth 1 -type d | wc -l)"
  [ "$actual" -eq "$expected" ] || { echo "组装后 skill 数量 $actual，期望 $expected" >&2; exit 1; }
  if [ -n "$(find "$root/.dsh" "$root/.qoder" -type l -print -quit)" ]; then
    echo "组装结果包含软链" >&2
    exit 1
  fi
  for dir in "$root/.dsh/skills"/*; do
    [ -d "$dir" ] || continue
    name="$(basename "$dir")"
    [ -f "$dir/SKILL.md" ] || { echo "缺少 $name/SKILL.md" >&2; exit 1; }
    front="$(sed -n 's/^name:[[:space:]]*//p' "$dir/SKILL.md" | head -n 1 | tr -d '\r')"
    [ "$front" = "$name" ] || { echo "$name 的 frontmatter name 为 '$front'" >&2; exit 1; }
  done
  [ -f "$root/.qoder/rules/global-agent-behavior-constraints.md" ] || { echo "Qoder rules 缺失" >&2; exit 1; }
  check_rules_entry qoder "$root/.qoder/rules/global-agent-behavior-constraints.md"
  echo "组装校验通过：$actual 个 skill，0 个软链"
}

case "$MODE" in
  dev)
    assemble_into "$REPO_ROOT"
    check_assembly "$REPO_ROOT"
    ;;
  qoder)
    assemble_qoder_local
    echo "Qoder 本地市场包已生成：plugin/plugins/qoder（生成目录不提交）"
    ;;
  --check)
    tmp="$(mktemp -d)"
    trap 'rm -rf "$tmp"' EXIT
    assemble_into "$tmp"
    check_assembly "$tmp"
    ;;
  -h|--help) usage ;;
  *) usage >&2; exit 2 ;;
esac
