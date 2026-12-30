#!/usr/bin/env bash
# Install local release artifacts into the two Qoder CLIs and clean up the old-version caches of digital-human.
set -euo pipefail

usage() {
  cat <<'EOF'
Usage: scripts/install-local.sh <version> [--apply] [--zip <path>] [--sha256 <path>]

Default dry-run: validate the artifact, the manifests and caches of the two CLIs, print what would be installed and removed, and change no files.
Only --apply installs into qodercli and qoderclicn, and removes the old-version caches of digital-human on both sides.

<version> must be X.Y.Z; by default it reads digital-human-qoder-<version>.zip
and the corresponding .sha256 from the repository root (run scripts/dist.sh --require-tag first).
Environment variables: QODER_CLI_BIN, QODER_CN_CLI_BIN, QODER_CLI_HOME, QODER_CN_CLI_HOME.
Each CLI runs with its config directory pinned to its home, ignoring inherited Qoder config/home variables.
EOF
}

die() {
  echo "error: $*" >&2
  exit 1
}

note() {
  printf '%s\n' "$*"
}

VERSION=""
APPLY=0
ZIP=""
SHA=""
while [ "$#" -gt 0 ]; do
  case "$1" in
    --apply)
      APPLY=1
      shift
      ;;
    --zip)
      [ "$#" -ge 2 ] || die "--zip requires a path"
      ZIP="$2"
      shift 2
      ;;
    --sha256)
      [ "$#" -ge 2 ] || die "--sha256 requires a path"
      SHA="$2"
      shift 2
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    -*)
      usage >&2
      exit 2
      ;;
    *)
      [ -z "$VERSION" ] || die "unexpected argument: $1"
      VERSION="$1"
      shift
      ;;
  esac
done
[ -n "$VERSION" ] || {
  usage >&2
  exit 2
}
[[ "$VERSION" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || die "version must be X.Y.Z: $VERSION"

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

ZIP="${ZIP:-$REPO_ROOT/digital-human-qoder-$VERSION.zip}"
if [ -z "$SHA" ]; then
  case "$ZIP" in
    *.zip) SHA="${ZIP%.zip}.sha256" ;;
    *) SHA="$ZIP.sha256" ;;
  esac
fi
[ -f "$ZIP" ] || die "missing artifact: $ZIP (run scripts/dist.sh --require-tag first)"
[ -f "$SHA" ] || die "missing checksum: $SHA"
ZIP_DIR="$(cd "$(dirname "$ZIP")" >/dev/null 2>&1 && pwd)"
ZIP="$ZIP_DIR/$(basename "$ZIP")"
SHA="$ZIP_DIR/$(basename "$SHA")"

QODER_CLI_BIN="${QODER_CLI_BIN:-qodercli}"
QODER_CN_CLI_BIN="${QODER_CN_CLI_BIN:-qoderclicn}"
QODER_CLI_HOME="${QODER_CLI_HOME:-$HOME/.qoder}"
QODER_CN_CLI_HOME="${QODER_CN_CLI_HOME:-$HOME/.qoder-cn}"

resolve_bin() {
  local bin="$1"
  if [[ "$bin" == */* ]]; then
    [ -x "$bin" ] || die "executable not found: $bin"
    printf '%s\n' "$bin"
  else
    command -v "$bin" 2>/dev/null || die "missing command: $bin"
  fi
}

QODER_CLI="$(resolve_bin "$QODER_CLI_BIN")"
QODER_CN_CLI="$(resolve_bin "$QODER_CN_CLI_BIN")"

command -v python3 >/dev/null 2>&1 || die "missing command: python3"
command -v sha256sum >/dev/null 2>&1 || die "missing command: sha256sum"

EXTRACT_DIR=""
BACKUP_DIR=""
SUCCESS=0

cleanup() {
  local status=$?
  if [ -n "$EXTRACT_DIR" ]; then
    rm -rf "$EXTRACT_DIR"
  fi
  if [ -n "$BACKUP_DIR" ]; then
    if [ "$SUCCESS" -eq 1 ]; then
      rm -rf "$BACKUP_DIR"
    else
      echo "kept manifest backup: $BACKUP_DIR" >&2
    fi
  fi
  exit "$status"
}
trap cleanup EXIT

note "validating artifact: $(basename "$ZIP")"
(
  cd "$ZIP_DIR"
  sha256sum -c "$(basename "$SHA")" >/dev/null
) || die "SHA256 verification failed"

EXTRACT_DIR="$(mktemp -d "${TMPDIR:-/tmp}/qoder-install-local.XXXXXX")"
PKG_DIR="$EXTRACT_DIR/pkg"
mkdir -p "$PKG_DIR"
python3 -m zipfile -e "$ZIP" "$PKG_DIR" || die "extraction failed"
[ -z "$(find "$PKG_DIR" -type l -print -quit)" ] || die "the package contains symlinks"
[ -f "$PKG_DIR/.qoder-plugin/plugin.json" ] || die ".qoder-plugin/plugin.json missing from the package"
PKG_VERSION="$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1], encoding="utf-8")).get("version", ""))' "$PKG_DIR/.qoder-plugin/plugin.json")"
[ "$PKG_VERSION" = "$VERSION" ] || die "embedded version $PKG_VERSION does not match target $VERSION"
for required in rules/digital-human.md hooks/hooks.json; do
  [ -f "$PKG_DIR/$required" ] || die "$required missing from the package"
done
[ -d "$PKG_DIR/skills" ] || die "skills missing from the package"
SKILL_COUNT="$(find "$PKG_DIR/skills" -mindepth 2 -maxdepth 2 -name SKILL.md | wc -l | tr -d '[:space:]')"
[ "$SKILL_COUNT" = "21" ] || die "in-package skill count is $SKILL_COUNT, expected 21"

cache_root() {
  printf '%s\n' "$1/plugins/cache/local/digital-human"
}

manifest_path() {
  printf '%s\n' "$1/plugins/installed_plugins_v2.json"
}

version_gt() {
  [ "$1" != "$2" ] && [ "$(printf '%s\n%s\n' "$1" "$2" | sort -V | tail -n 1)" = "$1" ]
}

manifest_state() {
  local mode="$1" home="$2"
  python3 - "$mode" "$home" "$VERSION" <<'PY'
import json
import os
import re
import stat
import sys
from pathlib import Path

mode, home, target = sys.argv[1], Path(sys.argv[2]), sys.argv[3]
manifest = home / "plugins/installed_plugins_v2.json"
cache_root = (home / "plugins/cache/local/digital-human").resolve()
key = "digital-human@local"


def fail(message):
    print(f"manifest error: {message}", file=sys.stderr)
    sys.exit(1)


def version_tuple(value):
    if not isinstance(value, str) or not re.fullmatch(r"\d+\.\d+\.\d+", value):
        fail(f"invalid version: {value!r}")
    return tuple(int(part) for part in value.split("."))


def valid_path(entry, version):
    path = entry.get("installPath")
    if not isinstance(path, str) or not path:
        return False
    resolved = Path(path).resolve()
    try:
        resolved.relative_to(cache_root)
    except ValueError:
        return False
    return resolved.name == version


if not manifest.exists():
    if mode == "precheck":
        sys.exit(0)
    fail(f"missing {manifest}")

data = json.loads(manifest.read_text(encoding="utf-8"))
plugins = data.get("plugins")
if not isinstance(plugins, dict):
    fail("plugins is not an object")
entries = plugins.get(key, [])
if not isinstance(entries, list):
    fail(f"{key} is not an array")

target_entries = []
old_entries = []
for entry in entries:
    if not isinstance(entry, dict):
        fail(f"{key} contains a non-object entry")
    version = entry.get("version")
    version_tuple(version)
    if version_tuple(version) > version_tuple(target):
        fail(f"{key} contains a higher version {version}")
    if entry.get("scope") != "user":
        fail(f"{key} {version} is not user scope")
    if not valid_path(entry, version):
        fail(f"{key} {version} has an abnormal install path")
    if version == target:
        target_entries.append(entry)
    else:
        old_entries.append(entry)

if mode == "precheck":
    print("\n".join(entry["version"] for entry in entries))
    sys.exit(0)
if mode != "prune":
    fail(f"unknown mode {mode}")
if len(target_entries) != 1:
    fail(f"{key} target version {target} has {len(target_entries)} entries, expected 1")

if old_entries:
    plugins[key] = target_entries
    tmp = manifest.with_name(manifest.name + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.chmod(stat.S_IMODE(manifest.stat().st_mode))
    os.replace(tmp, manifest)
    print("\n".join(entry["version"] for entry in old_entries))
PY
}

list_cache_versions() {
  local home="$1" root dir name
  root="$(cache_root "$home")"
  [ -e "$root" ] || return 0
  [ ! -L "$root" ] || die "cache directory is a symlink: $root"
  [ -d "$root" ] || die "cache path is not a directory: $root"
  for dir in "$root"/*; do
    [ -e "$dir" ] || continue
    if [ ! -d "$dir" ] || [ -L "$dir" ]; then
      die "cache entry is not a regular directory: $dir"
    fi
    name="$(basename "$dir")"
    [[ "$name" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || die "cache directory name is not a version: $dir"
    if version_gt "$name" "$VERSION"; then
      die "the cache contains a version newer than the target: $name ($dir)"
    fi
    printf '%s\n' "$name"
  done
}

run_cli() {
  local label="$1" home="$2" bin="$3"
  shift 3
  case "$label" in
    qodercli)
      env -u QODER_HOME -u QODER_CONFIG_DIR -u QODERCN_HOME -u QODERCN_CONFIG_DIR \
        QODER_CONFIG_DIR="$home" "$bin" "$@"
      ;;
    qoderclicn)
      env -u QODER_HOME -u QODER_CONFIG_DIR -u QODERCN_HOME -u QODERCN_CONFIG_DIR \
        QODERCN_CONFIG_DIR="$home" "$bin" "$@"
      ;;
    *)
      die "unknown CLI label: $label"
      ;;
  esac
}

install_cli() {
  local bin="$1" label="$2" home="$3" out path
  note "[$label] installing $VERSION"
  if ! out="$(run_cli "$label" "$home" "$bin" plugins install "$PKG_DIR" --scope user --json 2>&1)"; then
    printf '%s\n' "$out" >&2
    die "[$label] installation failed"
  fi
  if ! path="$(printf '%s' "$out" | python3 -c '
import json, sys
try:
    data = json.load(sys.stdin)
except Exception:
    sys.exit(2)
if data.get("ok") is not True or data.get("pluginId") != "digital-human@local" or data.get("version") != sys.argv[1]:
    sys.exit(1)
print(data.get("path", ""))
' "$VERSION")"; then
    printf '%s\n' "$out" >&2
    die "[$label] install output is not the expected JSON"
  fi
  note "[$label] installed: ${path:-$VERSION}"
}

cleanup_cache() {
  local home="$1" label="$2" root dir name
  root="$(cache_root "$home")"
  [ -d "$root" ] || return 0
  for dir in "$root"/*; do
    [ -e "$dir" ] || continue
    name="$(basename "$dir")"
    [ "$name" = "$VERSION" ] && continue
    if version_gt "$name" "$VERSION"; then
      die "[$label] the cache contains a higher version $name; refusing to remove"
    fi
    if grep -RslI --exclude-dir=cache --exclude-dir=data -- "digital-human/$name" "$home/plugins" >/dev/null 2>&1; then
      die "[$label] configuration still references the old version $name; stopping cleanup"
    fi
    note "[$label] removing old cache: $dir"
    rm -rf -- "$dir"
  done
}

assert_installed() {
  local home="$1" label="$2" root dir count
  root="$(cache_root "$home")"
  dir="$root/$VERSION"
  if [ ! -d "$dir" ] || [ -L "$dir" ]; then
    die "[$label] cache directory missing: $dir"
  fi
  [ -f "$dir/.qoder-plugin/plugin.json" ] || die "[$label] cache is missing the plugin manifest"
  PKG_VERSION="$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1], encoding="utf-8")).get("version", ""))' "$dir/.qoder-plugin/plugin.json")"
  [ "$PKG_VERSION" = "$VERSION" ] || die "[$label] cache version $PKG_VERSION does not match the target"
  for required in rules/digital-human.md hooks/hooks.json; do
    [ -f "$dir/$required" ] || die "[$label] cache is missing $required"
  done
  count="$(find "$dir/skills" -mindepth 2 -maxdepth 2 -name SKILL.md | wc -l | tr -d '[:space:]')"
  [ "$count" = "21" ] || die "[$label] cache skill count is $count, expected 21"
  return 0
}

assert_only_version() {
  local home="$1" label="$2" root dir name found=0
  root="$(cache_root "$home")"
  [ -d "$root" ] || die "[$label] cache directory missing: $root"
  for dir in "$root"/*; do
    [ -e "$dir" ] || continue
    name="$(basename "$dir")"
    [ "$name" = "$VERSION" ] || die "[$label] old version still present after cleanup: $name"
    if [ ! -d "$dir" ] || [ -L "$dir" ]; then
      die "[$label] cache entry is not a regular directory: $dir"
    fi
    found=1
  done
  [ "$found" -eq 1 ] || die "[$label] $VERSION not found in the cache"
}

LEGACY_PLUGIN_NAME="project-manager-digital-human"

cleanup_legacy() {
  local home="$1" label="$2" bin="$3" legacy_key legacy_root present out
  legacy_key="${LEGACY_PLUGIN_NAME}@local"
  legacy_root="$home/plugins/cache/local/$LEGACY_PLUGIN_NAME"
  present="$(python3 - "$home" "$legacy_key" <<'PY'
import json, sys
from pathlib import Path
manifest = Path(sys.argv[1]) / "plugins/installed_plugins_v2.json"
if not manifest.exists():
    sys.exit(0)
try:
    data = json.loads(manifest.read_text(encoding="utf-8"))
except Exception:
    sys.exit(0)
plugins = data.get("plugins") if isinstance(data, dict) else None
if isinstance(plugins, dict) and sys.argv[2] in plugins:
    print("1")
PY
)"
  if [ -z "$present" ] && [ ! -e "$legacy_root" ]; then
    return 0
  fi
  note "[$label] removing legacy $LEGACY_PLUGIN_NAME installation"
  if [ -n "$present" ]; then
    if ! out="$(run_cli "$label" "$home" "$bin" plugins uninstall "$LEGACY_PLUGIN_NAME" --scope user 2>&1)"; then
      note "[$label] legacy uninstall command failed; pruning manifest directly"
    fi
    python3 - "$home" "$legacy_key" <<'PY'
import json, sys
from pathlib import Path
manifest = Path(sys.argv[1]) / "plugins/installed_plugins_v2.json"
key = sys.argv[2]
if not manifest.exists():
    sys.exit(0)
data = json.loads(manifest.read_text(encoding="utf-8"))
plugins = data.get("plugins")
if isinstance(plugins, dict) and key in plugins:
    del plugins[key]
    tmp = manifest.with_name(manifest.name + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(manifest)
PY
  fi
  if [ -e "$legacy_root" ]; then
    rm -rf -- "$legacy_root"
  fi
}

assert_list() {
  local bin="$1" label="$2" home="$3" out
  out="$(run_cli "$label" "$home" "$bin" plugins list 2>&1)" || die "[$label] plugins list failed"
  printf '%s\n' "$out" | grep -Fq "digital-human@local v$VERSION" || die "[$label] digital-human@local v$VERSION not listed"
}

precheck_home() {
  local home="$1" label="$2" versions
  note "[$label] manifest: $(manifest_path "$home")"
  if [ -f "$(manifest_path "$home")" ]; then
    versions="$(manifest_state precheck "$home")"
    note "[$label] registered versions: ${versions:-none}"
  else
    note "[$label] no plugin manifest yet"
  fi
  versions="$(list_cache_versions "$home")"
  note "[$label] cache versions: ${versions:-none}"
}

note "target version: $VERSION"
note "Qoder CLI: $QODER_CLI"
note "Qoder CN CLI: $QODER_CN_CLI"
precheck_home "$QODER_CLI_HOME" "qodercli"
precheck_home "$QODER_CN_CLI_HOME" "qoderclicn"

if [ "$APPLY" -eq 0 ]; then
  note "[dry-run] would install into both CLIs and remove digital-human caches other than $VERSION; no files changed"
  note "[dry-run] rerun with --apply after confirming"
  exit 0
fi

BACKUP_DIR="$(mktemp -d "${TMPDIR:-/tmp}/qoder-install-local-backup.XXXXXX")"
for home in "$QODER_CLI_HOME" "$QODER_CN_CLI_HOME"; do
  manifest="$(manifest_path "$home")"
  if [ -f "$manifest" ]; then
    cp -- "$manifest" "$BACKUP_DIR/$(basename "$home")-$(basename "$manifest")"
  fi
done
note "manifest backup: $BACKUP_DIR"

install_cli "$QODER_CLI" "qodercli" "$QODER_CLI_HOME"
install_cli "$QODER_CN_CLI" "qoderclicn" "$QODER_CN_CLI_HOME"

for home in "$QODER_CLI_HOME" "$QODER_CN_CLI_HOME"; do
  case "$home" in
    "$QODER_CLI_HOME") label="qodercli" ;;
    *) label="qoderclicn" ;;
  esac
  pruned="$(manifest_state prune "$home")"
  if [ -n "$pruned" ]; then
    note "[$label] pruned old manifest entries: $pruned"
  fi
  cleanup_cache "$home" "$label"
  assert_installed "$home" "$label"
  assert_only_version "$home" "$label"
done

for home in "$QODER_CLI_HOME" "$QODER_CN_CLI_HOME"; do
  case "$home" in
    "$QODER_CLI_HOME") cleanup_legacy "$home" "qodercli" "$QODER_CLI" ;;
    *) cleanup_legacy "$home" "qoderclicn" "$QODER_CN_CLI" ;;
  esac
done

assert_list "$QODER_CLI" "qodercli" "$QODER_CLI_HOME"
assert_list "$QODER_CN_CLI" "qoderclicn" "$QODER_CN_CLI_HOME"
SUCCESS=1
note "done: both CLIs have digital-human@local $VERSION; old-version caches removed"
