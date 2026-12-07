#!/usr/bin/env bash
# 从顶层真源组装自包含包：不依赖包内软链，复制 skills/rules/shared 内容并附双许可证。
set -euo pipefail

usage() {
  cat <<'EOF'
用法: scripts/materialize.sh <qoder|qwen|dsh> <目标目录>

Qoder/Qwen 从 plugins/<包> 的清单与 hooks，加上顶层 skills/、rules/、shared/ 组装；
DSH 从仓库根清单与 plugins/dsh，加上顶层 skills/、rules/ 组装。
目标目录必须是新路径；产物自包含、无软链，供本地校验或打包使用。
EOF
}

case "${1:-}" in
  qoder|qwen|dsh) ;;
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
if [ ! -d "$REPO_ROOT/skills" ] || [ ! -d "$REPO_ROOT/rules" ]; then
  echo "仓库根目录无效: $REPO_ROOT" >&2
  exit 1
fi
PACKAGE="$REPO_ROOT/plugins/$1"
TARGET="$2"

if [ "$1" = qoder ] || [ "$1" = qwen ]; then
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
    "$REPO_ROOT/rules/global-user-constraints.md" > "$target"
}

case "$1" in
  dsh)
    # DSH bundle 的清单在仓库根，源码与 patch 在 plugins/dsh，skill/规则在根级目录
    mkdir -p "$BUILD/plugins/dsh"
    cp "$REPO_ROOT/package.json" "$BUILD/package.json"
    cp -a "$REPO_ROOT/plugins/dsh/src" "$BUILD/plugins/dsh/src"
    cp "$REPO_ROOT/plugins/dsh/cordis.patch.yml" "$REPO_ROOT/plugins/dsh/README.md" "$BUILD/plugins/dsh/"
    cp -a "$REPO_ROOT/skills" "$BUILD/skills"
    cp -a "$REPO_ROOT/locale" "$BUILD/locale"
    cp -a "$REPO_ROOT/docs" "$BUILD/docs"
    cp "$REPO_ROOT/icon.svg" "$BUILD/icon.svg"
    mkdir -p "$BUILD/rules"
    cp "$REPO_ROOT/rules/global-user-constraints.md" "$BUILD/rules/global-user-constraints.md"
    cp "$REPO_ROOT/plugins/dsh/README.md" "$BUILD/README.md"
    ;;
  qoder)
    cp -a "$PACKAGE/.qoder-plugin" "$PACKAGE/hooks" "$PACKAGE/README.md" "$BUILD/"
    cp -a "$REPO_ROOT/skills" "$BUILD/skills"
    mkdir -p "$BUILD/rules"
    write_rules_entry qoder "$BUILD/rules/global-user-constraints.md"
    cp -a "$REPO_ROOT/shared/commands" "$BUILD/commands"
    cp -a "$REPO_ROOT/shared/scripts" "$BUILD/scripts"
    ;;
  qwen)
    cp -a "$PACKAGE/qwen-extension.json" "$PACKAGE/hooks" "$PACKAGE/README.md" "$BUILD/"
    cp -a "$REPO_ROOT/skills" "$BUILD/skills"
    mkdir -p "$BUILD/constraints"
    cp "$REPO_ROOT/rules/global-user-constraints.md" "$BUILD/constraints/global-user-constraints.md"
    cp -a "$REPO_ROOT/shared/commands" "$BUILD/commands"
    cp -a "$REPO_ROOT/shared/scripts" "$BUILD/scripts"
    ;;
esac
cp "$REPO_ROOT/LICENSE" "$REPO_ROOT/LICENSE-CC-BY-4.0.txt" "$REPO_ROOT/LICENSE-MIT.txt" "$REPO_ROOT/THIRD-PARTY-NOTICES.md" "$BUILD/"
mv "$BUILD" "$TARGET"
trap - EXIT
echo "已组装: $1 -> $TARGET"
