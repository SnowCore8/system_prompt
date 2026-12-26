#!/usr/bin/env bash
# Assemble project-level entries for both ends from the plugin/ source of truth; generated directories are not committed, avoiding symlink and copy drift.
set -euo pipefail

usage() {
  cat <<'EOF'
Usage: scripts/assemble.sh [dev|qoder|--check]

dev     generates .dsh/skills, .qoder/rules, .qoder/skills;
        these directories are ignored by .gitignore and not committed.
qoder   generates skills/rules/commands/scripts for plugin/plugins/qoder, for the Qoder local marketplace;
        generated directories are ignored by .gitignore and not committed.
--check assembles into a temporary directory and validates 17 skills, the Qoder rules entry, and zero symlinks; does not modify the workspace.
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
  echo "invalid plugin directory: $PLUGIN_ROOT" >&2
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
  [ "$actual" = "$expected" ] || { echo "$file is missing the $platform front matter" >&2; exit 1; }
  expected="$(cat "$PLUGIN_ROOT/rules/global-agent-behavior-constraints.md")"
  body="$(tail -n +$((lines + 1)) "$file")"
  [ "$body" = "$expected" ] || { echo "$file body does not match plugin/rules/global-agent-behavior-constraints.md" >&2; exit 1; }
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
  [ "$expected" -eq 17 ] || { echo "source skill count is $expected, expected 17" >&2; exit 1; }
  actual="$(find "$root/.dsh/skills" -mindepth 1 -maxdepth 1 -type d | wc -l)"
  [ "$actual" -eq "$expected" ] || { echo "assembled skill count is $actual, expected $expected" >&2; exit 1; }
  if [ -n "$(find "$root/.dsh" "$root/.qoder" -type l -print -quit)" ]; then
    echo "assembly result contains symlinks" >&2
    exit 1
  fi
  for dir in "$root/.dsh/skills"/*; do
    [ -d "$dir" ] || continue
    name="$(basename "$dir")"
    [ -f "$dir/SKILL.md" ] || { echo "missing $name/SKILL.md" >&2; exit 1; }
    front="$(sed -n 's/^name:[[:space:]]*//p' "$dir/SKILL.md" | head -n 1 | tr -d '\r')"
    [ "$front" = "$name" ] || { echo "$name frontmatter name is '$front'" >&2; exit 1; }
  done
  [ -f "$root/.qoder/rules/global-agent-behavior-constraints.md" ] || { echo "Qoder rules is missing" >&2; exit 1; }
  check_rules_entry qoder "$root/.qoder/rules/global-agent-behavior-constraints.md"
  echo "assembly check passed: $actual skills, 0 symlinks"
}

case "$MODE" in
  dev)
    assemble_into "$REPO_ROOT"
    check_assembly "$REPO_ROOT"
    ;;
  qoder)
    assemble_qoder_local
    echo "Qoder local marketplace package generated: plugin/plugins/qoder (generated directories are not committed)"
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
