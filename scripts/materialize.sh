#!/usr/bin/env bash
# 从顶层真源组装自包含包：不依赖包内软链，复制 skills/rules/shared 内容并附双许可证。
set -euo pipefail

usage() {
  cat <<'EOF'
用法: scripts/materialize.sh <qoder|qwen|dsh|mcp> <目标目录>

Qoder/Qwen 从 plugins/<包> 的清单与 hooks，加上顶层 skills/、rules/、shared/ 组装；
DSH 从仓库根清单与 plugins/dsh，加上顶层 skills/、rules/ 组装；
MCP 从 mcp/ 清单与源码，加上顶层 skills/、rules/ 组装为内部包布局，仅用于校验与内置打包，
不作为独立 npm 包发布。
目标目录必须是新路径；产物自包含、无软链，供本地校验或打包使用。
EOF
}

case "${1:-}" in
  qoder|qwen|dsh|mcp) ;;
  -h|--help) usage; exit 0 ;;
  *) usage >&2; exit 2 ;;
esac
[ -n "${2:-}" ] || { usage >&2; exit 2; }

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PACKAGE="$REPO_ROOT/plugins/$1"
TARGET="$2"

if [ "$1" = qoder ] || [ "$1" = qwen ]; then
  [ -d "$PACKAGE" ] || { echo "包不存在: $PACKAGE" >&2; exit 1; }
fi
[ ! -e "$TARGET" ] || { echo "目标已存在: $TARGET" >&2; exit 1; }

write_rules_entry() {
  local platform="$1" target="$2"
  cat "$REPO_ROOT/scripts/rules-front-matter/$platform.yml" \
    "$REPO_ROOT/rules/global-user-constraints.md" > "$target"
}

mkdir -p "$TARGET"
case "$1" in
  dsh)
    # DSH bundle 的清单在仓库根，源码与 patch 在 plugins/dsh，skill/规则在根级目录
    mkdir -p "$TARGET/plugins/dsh"
    cp "$REPO_ROOT/package.json" "$TARGET/package.json"
    cp -a "$REPO_ROOT/plugins/dsh/src" "$TARGET/plugins/dsh/src"
    cp "$REPO_ROOT/plugins/dsh/cordis.patch.yml" "$REPO_ROOT/plugins/dsh/README.md" "$TARGET/plugins/dsh/"
    cp -a "$REPO_ROOT/skills" "$TARGET/skills"
    cp -a "$REPO_ROOT/locale" "$TARGET/locale"
    cp -a "$REPO_ROOT/docs" "$TARGET/docs"
    cp "$REPO_ROOT/icon.svg" "$TARGET/icon.svg"
    mkdir -p "$TARGET/rules"
    cp "$REPO_ROOT/rules/global-user-constraints.md" "$TARGET/rules/global-user-constraints.md"
    mkdir -p "$TARGET/mcp"
    cp "$REPO_ROOT/mcp/package.json" "$TARGET/mcp/package.json"
    node "$REPO_ROOT/scripts/bundle-mcp.mjs" "$TARGET/mcp/server.mjs"
    [ -s "$TARGET/mcp/server.mjs" ] || { echo "DSH MCP 打包失败" >&2; exit 1; }
    cp "$REPO_ROOT/plugins/dsh/README.md" "$TARGET/README.md"
    ;;
  qoder)
    cp -a "$PACKAGE/.qoder-plugin" "$PACKAGE/hooks" "$PACKAGE/README.md" "$PACKAGE/.mcp.json" "$TARGET/"
    cp -a "$REPO_ROOT/skills" "$TARGET/skills"
    mkdir -p "$TARGET/rules" "$TARGET/mcp"
    write_rules_entry qoder "$TARGET/rules/global-user-constraints.md"
    cp -a "$REPO_ROOT/shared/commands" "$TARGET/commands"
    cp -a "$REPO_ROOT/shared/scripts" "$TARGET/scripts"
    cp "$REPO_ROOT/mcp/package.json" "$TARGET/mcp/package.json"
    node "$REPO_ROOT/scripts/bundle-mcp.mjs" "$TARGET/mcp/se-mcp.mjs"
    [ -s "$TARGET/mcp/se-mcp.mjs" ] || { echo "Qoder MCP 打包失败" >&2; exit 1; }
    ;;
  qwen)
    cp -a "$PACKAGE/qwen-extension.json" "$PACKAGE/hooks" "$PACKAGE/README.md" "$TARGET/"
    cp -a "$REPO_ROOT/skills" "$TARGET/skills"
    mkdir -p "$TARGET/constraints" "$TARGET/mcp"
    cp "$REPO_ROOT/rules/global-user-constraints.md" "$TARGET/constraints/global-user-constraints.md"
    cp -a "$REPO_ROOT/shared/commands" "$TARGET/commands"
    cp -a "$REPO_ROOT/shared/scripts" "$TARGET/scripts"
    rm -f "$TARGET/scripts/inject-constraints.js" "$TARGET/scripts/inject-compact.js"
    cp "$REPO_ROOT/mcp/package.json" "$TARGET/mcp/package.json"
    node "$REPO_ROOT/scripts/bundle-mcp.mjs" "$TARGET/mcp/se-mcp.mjs"
    [ -s "$TARGET/mcp/se-mcp.mjs" ] || { echo "Qwen MCP 打包失败" >&2; exit 1; }
    ;;
  mcp)
    # 独立 MCP 包：清单与源码来自 mcp/，运行期与仓库同形读取包根 rules/ 与 skills/
    cp "$REPO_ROOT/mcp/package.json" "$REPO_ROOT/mcp/server.mjs" "$REPO_ROOT/mcp/README.md" "$TARGET/"
    cp -a "$REPO_ROOT/mcp/src" "$TARGET/src"
    cp -a "$REPO_ROOT/skills" "$TARGET/skills"
    mkdir -p "$TARGET/rules"
    cp "$REPO_ROOT/rules/global-user-constraints.md" "$TARGET/rules/global-user-constraints.md"
    ;;
esac
cp "$REPO_ROOT/LICENSE" "$REPO_ROOT/LICENSE-CC-BY-4.0.txt" "$REPO_ROOT/LICENSE-MIT.txt" "$REPO_ROOT/THIRD-PARTY-NOTICES.md" "$TARGET/"
echo "已组装: $1 -> $TARGET"
