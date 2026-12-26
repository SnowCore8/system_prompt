#!/usr/bin/env bash
# Assemble a self-contained package from the plugin/ source of truth: no in-package symlinks, copies skills/rules/shared content, and ships both licenses.
set -euo pipefail

usage() {
  cat <<'EOF'
Usage: scripts/materialize.sh <qoder|dsh> <target directory>

Qoder is assembled from the plugin/plugins/qoder manifest, hooks, assets, and README, plus skills/, rules/, and shared/ under plugin/;
DSH is assembled from plugin/package.json and plugin/plugins/dsh, plus skills/ and rules/ under plugin/.
The target directory must be a new path; the artifact is self-contained and symlink-free, for local validation or packaging.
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
  echo "invalid plugin directory: $PLUGIN_ROOT" >&2
  exit 1
fi
PACKAGE="$PLUGIN_ROOT/plugins/$1"
TARGET="$2"

if [ "$1" = qoder ]; then
  [ -d "$PACKAGE" ] || { echo "package does not exist: $PACKAGE" >&2; exit 1; }
fi
[ ! -e "$TARGET" ] || { echo "target already exists: $TARGET" >&2; exit 1; }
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
    # The DSH bundle manifest is at the plugin root; the source and patch are at plugin/plugins/dsh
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
echo "assembled: $1 -> $TARGET"
