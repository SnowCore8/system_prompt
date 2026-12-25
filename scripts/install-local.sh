#!/usr/bin/env bash
# 安装本地发布制品到两个 Qoder CLI，并清理 global-agent-behavior-constraints 的旧版本缓存。
set -euo pipefail

usage() {
  cat <<'EOF'
用法: scripts/install-local.sh <version> [--apply] [--zip <path>] [--sha256 <path>]

默认 dry-run：校验制品、两个 CLI 的清单与缓存，打印将安装和删除的内容，不改动文件。
--apply 才安装到 qodercli 与 qoderclicn，并删除两侧 global-agent-behavior-constraints 的旧版本缓存。

<version> 必须是 X.Y.Z；默认读取仓库根的 global-agent-behavior-constraints-qoder-<version>.zip
与对应的 .sha256（先运行 scripts/dist.sh --require-tag）。
环境变量: QODER_CLI_BIN、QODER_CN_CLI_BIN、QODER_CLI_HOME、QODER_CN_CLI_HOME。
EOF
}

die() {
  echo "错误: $*" >&2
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
      [ "$#" -ge 2 ] || die "--zip 需要路径"
      ZIP="$2"
      shift 2
      ;;
    --sha256)
      [ "$#" -ge 2 ] || die "--sha256 需要路径"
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
      [ -z "$VERSION" ] || die "多余参数: $1"
      VERSION="$1"
      shift
      ;;
  esac
done
[ -n "$VERSION" ] || {
  usage >&2
  exit 2
}
[[ "$VERSION" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || die "version 必须是 X.Y.Z: $VERSION"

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

ZIP="${ZIP:-$REPO_ROOT/global-agent-behavior-constraints-qoder-$VERSION.zip}"
if [ -z "$SHA" ]; then
  case "$ZIP" in
    *.zip) SHA="${ZIP%.zip}.sha256" ;;
    *) SHA="$ZIP.sha256" ;;
  esac
fi
[ -f "$ZIP" ] || die "缺少制品: $ZIP（先运行 scripts/dist.sh --require-tag）"
[ -f "$SHA" ] || die "缺少校验和: $SHA"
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
    [ -x "$bin" ] || die "找不到可执行文件: $bin"
    printf '%s\n' "$bin"
  else
    command -v "$bin" 2>/dev/null || die "缺少命令: $bin"
  fi
}

QODER_CLI="$(resolve_bin "$QODER_CLI_BIN")"
QODER_CN_CLI="$(resolve_bin "$QODER_CN_CLI_BIN")"

command -v python3 >/dev/null 2>&1 || die "缺少命令: python3"
command -v sha256sum >/dev/null 2>&1 || die "缺少命令: sha256sum"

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
      echo "已保留清单备份: $BACKUP_DIR" >&2
    fi
  fi
  exit "$status"
}
trap cleanup EXIT

note "校验制品: $(basename "$ZIP")"
(
  cd "$ZIP_DIR"
  sha256sum -c "$(basename "$SHA")" >/dev/null
) || die "SHA256 校验失败"

EXTRACT_DIR="$(mktemp -d "${TMPDIR:-/tmp}/qoder-install-local.XXXXXX")"
PKG_DIR="$EXTRACT_DIR/pkg"
mkdir -p "$PKG_DIR"
python3 -m zipfile -e "$ZIP" "$PKG_DIR" || die "解压失败"
[ -z "$(find "$PKG_DIR" -type l -print -quit)" ] || die "包内包含软链"
[ -f "$PKG_DIR/.qoder-plugin/plugin.json" ] || die "包内缺少 .qoder-plugin/plugin.json"
PKG_VERSION="$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1], encoding="utf-8")).get("version", ""))' "$PKG_DIR/.qoder-plugin/plugin.json")"
[ "$PKG_VERSION" = "$VERSION" ] || die "包内版本 $PKG_VERSION 与目标 $VERSION 不一致"
for required in rules/global-agent-behavior-constraints.md hooks/hooks.json; do
  [ -f "$PKG_DIR/$required" ] || die "包内缺少 $required"
done
[ -d "$PKG_DIR/skills" ] || die "包内缺少 skills"
SKILL_COUNT="$(find "$PKG_DIR/skills" -mindepth 2 -maxdepth 2 -name SKILL.md | wc -l | tr -d '[:space:]')"
[ "$SKILL_COUNT" = "17" ] || die "包内 skill 数量为 $SKILL_COUNT，期望 17"

cache_root() {
  printf '%s\n' "$1/plugins/cache/local/global-agent-behavior-constraints"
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
cache_root = (home / "plugins/cache/local/global-agent-behavior-constraints").resolve()
key = "global-agent-behavior-constraints@local"


def fail(message):
    print(f"清单错误: {message}", file=sys.stderr)
    sys.exit(1)


def version_tuple(value):
    if not isinstance(value, str) or not re.fullmatch(r"\d+\.\d+\.\d+", value):
        fail(f"版本非法: {value!r}")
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
    fail(f"缺少 {manifest}")

data = json.loads(manifest.read_text(encoding="utf-8"))
plugins = data.get("plugins")
if not isinstance(plugins, dict):
    fail("plugins 不是对象")
entries = plugins.get(key, [])
if not isinstance(entries, list):
    fail(f"{key} 不是数组")

target_entries = []
old_entries = []
for entry in entries:
    if not isinstance(entry, dict):
        fail(f"{key} 包含非对象条目")
    version = entry.get("version")
    version_tuple(version)
    if version_tuple(version) > version_tuple(target):
        fail(f"{key} 包含更高版本 {version}")
    if entry.get("scope") != "user":
        fail(f"{key} 的 {version} 不是 user scope")
    if not valid_path(entry, version):
        fail(f"{key} 的 {version} 安装路径异常")
    if version == target:
        target_entries.append(entry)
    else:
        old_entries.append(entry)

if mode == "precheck":
    print("\n".join(entry["version"] for entry in entries))
    sys.exit(0)
if mode != "prune":
    fail(f"未知模式 {mode}")
if len(target_entries) != 1:
    fail(f"{key} 的目标版本 {target} 条目数为 {len(target_entries)}，期望 1")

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
  [ ! -L "$root" ] || die "缓存目录是软链: $root"
  [ -d "$root" ] || die "缓存路径不是目录: $root"
  for dir in "$root"/*; do
    [ -e "$dir" ] || continue
    if [ ! -d "$dir" ] || [ -L "$dir" ]; then
      die "缓存条目不是普通目录: $dir"
    fi
    name="$(basename "$dir")"
    [[ "$name" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || die "缓存目录名不是版本: $dir"
    if version_gt "$name" "$VERSION"; then
      die "缓存中存在比目标更新的版本 $name: $dir"
    fi
    printf '%s\n' "$name"
  done
}

install_cli() {
  local bin="$1" label="$2" out path
  note "[$label] 安装 $VERSION"
  if ! out="$("$bin" plugins install "$PKG_DIR" --scope user --json 2>&1)"; then
    printf '%s\n' "$out" >&2
    die "[$label] 安装失败"
  fi
  if ! path="$(printf '%s' "$out" | python3 -c '
import json, sys
try:
    data = json.load(sys.stdin)
except Exception:
    sys.exit(2)
if data.get("ok") is not True or data.get("pluginId") != "global-agent-behavior-constraints@local" or data.get("version") != sys.argv[1]:
    sys.exit(1)
print(data.get("path", ""))
' "$VERSION")"; then
    printf '%s\n' "$out" >&2
    die "[$label] 安装输出不是预期的 JSON"
  fi
  note "[$label] 已安装: ${path:-$VERSION}"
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
      die "[$label] 缓存中存在更高版本 $name，拒绝删除"
    fi
    if grep -RslI --exclude-dir=cache -- "global-agent-behavior-constraints/$name" "$home/plugins" >/dev/null 2>&1; then
      die "[$label] 仍有配置引用旧版本 $name，停止清理"
    fi
    note "[$label] 删除旧缓存: $dir"
    rm -rf -- "$dir"
  done
}

assert_installed() {
  local home="$1" label="$2" root dir count
  root="$(cache_root "$home")"
  dir="$root/$VERSION"
  if [ ! -d "$dir" ] || [ -L "$dir" ]; then
    die "[$label] 缺少缓存目录: $dir"
  fi
  [ -f "$dir/.qoder-plugin/plugin.json" ] || die "[$label] 缓存缺少插件清单"
  PKG_VERSION="$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1], encoding="utf-8")).get("version", ""))' "$dir/.qoder-plugin/plugin.json")"
  [ "$PKG_VERSION" = "$VERSION" ] || die "[$label] 缓存版本 $PKG_VERSION 与目标不一致"
  for required in rules/global-agent-behavior-constraints.md hooks/hooks.json; do
    [ -f "$dir/$required" ] || die "[$label] 缓存缺少 $required"
  done
  count="$(find "$dir/skills" -mindepth 2 -maxdepth 2 -name SKILL.md | wc -l | tr -d '[:space:]')"
  [ "$count" = "17" ] || die "[$label] 缓存 skill 数量为 $count，期望 17"
  return 0
}

assert_only_version() {
  local home="$1" label="$2" root dir name found=0
  root="$(cache_root "$home")"
  [ -d "$root" ] || die "[$label] 缺少缓存目录: $root"
  for dir in "$root"/*; do
    [ -e "$dir" ] || continue
    name="$(basename "$dir")"
    [ "$name" = "$VERSION" ] || die "[$label] 清理后仍有旧版本: $name"
    if [ ! -d "$dir" ] || [ -L "$dir" ]; then
      die "[$label] 缓存条目不是普通目录: $dir"
    fi
    found=1
  done
  [ "$found" -eq 1 ] || die "[$label] 缓存中没有 $VERSION"
}

assert_list() {
  local bin="$1" label="$2" out
  out="$("$bin" plugins list 2>&1)" || die "[$label] plugins list 失败"
  printf '%s\n' "$out" | grep -Fq "global-agent-behavior-constraints@local v$VERSION" || die "[$label] 未列出 global-agent-behavior-constraints@local v$VERSION"
}

precheck_home() {
  local home="$1" label="$2" versions
  note "[$label] 清单: $(manifest_path "$home")"
  if [ -f "$(manifest_path "$home")" ]; then
    versions="$(manifest_state precheck "$home")"
    note "[$label] 已登记版本: ${versions:-无}"
  else
    note "[$label] 尚无插件清单"
  fi
  versions="$(list_cache_versions "$home")"
  note "[$label] 缓存版本: ${versions:-无}"
}

note "目标版本: $VERSION"
note "Qoder CLI: $QODER_CLI"
note "Qoder CN CLI: $QODER_CN_CLI"
precheck_home "$QODER_CLI_HOME" "qodercli"
precheck_home "$QODER_CN_CLI_HOME" "qoderclicn"

if [ "$APPLY" -eq 0 ]; then
  note "[dry-run] 将安装到两个 CLI，并删除 global-agent-behavior-constraints 的非 $VERSION 缓存；未改动任何文件"
  note "[dry-run] 确认后重新运行并加 --apply"
  exit 0
fi

BACKUP_DIR="$(mktemp -d "${TMPDIR:-/tmp}/qoder-install-local-backup.XXXXXX")"
for home in "$QODER_CLI_HOME" "$QODER_CN_CLI_HOME"; do
  manifest="$(manifest_path "$home")"
  if [ -f "$manifest" ]; then
    cp -- "$manifest" "$BACKUP_DIR/$(basename "$home")-$(basename "$manifest")"
  fi
done
note "清单备份: $BACKUP_DIR"

install_cli "$QODER_CLI" "qodercli"
install_cli "$QODER_CN_CLI" "qoderclicn"

for home in "$QODER_CLI_HOME" "$QODER_CN_CLI_HOME"; do
  case "$home" in
    "$QODER_CLI_HOME") label="qodercli" ;;
    *) label="qoderclicn" ;;
  esac
  pruned="$(manifest_state prune "$home")"
  if [ -n "$pruned" ]; then
    note "[$label] 清理旧清单条目: $pruned"
  fi
  cleanup_cache "$home" "$label"
  assert_installed "$home" "$label"
  assert_only_version "$home" "$label"
done

assert_list "$QODER_CLI" "qodercli"
assert_list "$QODER_CN_CLI" "qoderclicn"
SUCCESS=1
note "完成：两个 CLI 均为 global-agent-behavior-constraints@local $VERSION，旧版本缓存已清理"
