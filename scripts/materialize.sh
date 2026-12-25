#!/usr/bin/env bash
# 从 plugin/ 真源组装自包含包：不依赖包内软链，复制 skills/rules/shared 内容并附双许可证。
set -euo pipefail

usage() {
  cat <<'EOF'
用法: scripts/materialize.sh <qoder|dsh> <目标目录>

Qoder 从 plugin/plugins/qoder 的清单、hooks、assets 与 README，加上 plugin/ 下的 skills/、rules/、shared/ 组装；
DSH 从 plugin/package.json 与 plugin/plugins/dsh，加上 plugin/ 下的 skills/、rules/ 组装。
目标目录必须是新路径；产物自包含、无软链，供本地校验或打包使用。
EOF
}

case "${1:-}" in
  qoder|dsh) ;;
  -h|--help) usage; exit 0 ;;
  *) usage >&2; exit 2 ;;
esac
[ -n "${2:-}" ] || { usage >&2; exit 2; }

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
if [ ! -d "$PLUGIN_ROOT/skills" ] || [ ! -d "$PLUGIN_ROOT/rules" ]; then
  echo "插件侧目录无效: $PLUGIN_ROOT" >&2
  exit 1
fi
PACKAGE="$PLUGIN_ROOT/plugins/$1"
TARGET="$2"

if [ "$1" = qoder ]; then
  [ -d "$PACKAGE" ] || { echo "包不存在: $PACKAGE" >&2; exit 1; }
fi
[ ! -e "$TARGET" ] || { echo "目标已存在: $TARGET" >&2; exit 1; }
mkdir -p "$(dirname "$TARGET")"
BUILD="$(mktemp -d "${TARGET}.tmp.XXXXXX")"
cleanup() { rm -rf "$BUILD"; }
trap cleanup EXIT

write_rules_entry() {
  local platform="$1" target="$2"
  cat "$REPO_ROOT/scripts/rules-front-matter/$platform.yml" \
    "$PLUGIN_ROOT/rules/global-agent-behavior-constraints.md" > "$target"
}

case "$1" in
  dsh)
    # DSH bundle 的清单在 plugin 根，源码与 patch 在 plugin/plugins/dsh
    mkdir -p "$BUILD/plugins/dsh"
    cp "$PLUGIN_ROOT/package.json" "$BUILD/package.json"
    cp -a "$PLUGIN_ROOT/plugins/dsh/src" "$BUILD/plugins/dsh/src"
    cp "$PLUGIN_ROOT/plugins/dsh/cordis.patch.yml" "$PLUGIN_ROOT/plugins/dsh/README.md" "$BUILD/plugins/dsh/"
    cp -a "$PLUGIN_ROOT/skills" "$BUILD/skills"
    cp -a "$PLUGIN_ROOT/locale" "$BUILD/locale"
    cp -a "$PLUGIN_ROOT/docs" "$BUILD/docs"
    cp "$PLUGIN_ROOT/icon.svg" "$BUILD/icon.svg"
    mkdir -p "$BUILD/rules"
    cp "$PLUGIN_ROOT/rules/global-agent-behavior-constraints.md" "$BUILD/rules/global-agent-behavior-constraints.md"
    cp "$PLUGIN_ROOT/plugins/dsh/README.md" "$BUILD/README.md"
    ;;
  qoder)
    cp -a "$PACKAGE/.qoder-plugin" "$PACKAGE/hooks" "$PACKAGE/assets" "$PACKAGE/README.md" "$BUILD/"
    cp -a "$PLUGIN_ROOT/skills" "$BUILD/skills"
    mkdir -p "$BUILD/rules"
    write_rules_entry qoder "$BUILD/rules/global-agent-behavior-constraints.md"
    cp -a "$PLUGIN_ROOT/shared/commands" "$BUILD/commands"
    cp -a "$PLUGIN_ROOT/shared/scripts" "$BUILD/scripts"
    ;;
esac
cp "$PLUGIN_ROOT/LICENSE" "$PLUGIN_ROOT/LICENSE-CC-BY-4.0.txt" "$PLUGIN_ROOT/LICENSE-MIT.txt" "$PLUGIN_ROOT/THIRD-PARTY-NOTICES.md" "$BUILD/"
mv "$BUILD" "$TARGET"
trap - EXIT
echo "已组装: $1 -> $TARGET"
