#!/usr/bin/env bash
# Package the Qoder and DeepSeek Harness packages separately; the version comes from each package manifest and is forced to match.
set -euo pipefail

usage() {
  cat <<'EOF'
Usage: scripts/dist.sh [--allow-dirty] [--no-validate] [--require-tag]

The two packages are plugin/plugins/qoder and plugin/plugins/dsh; the version comes from each package manifest:
the versions in `.qoder-plugin/plugin.json` and `package.json` must match (X.Y.Z),
and it outputs global-agent-behavior-constraints-<package name>-<version>.zip and the corresponding .sha256.

The Qoder package source includes the manifest, hooks, assets, and README; both packages are assembled by scripts/materialize.sh
from skills/, rules/, and shared/ under plugin/ into self-contained directories, without depending on symlinks; Qoder's plugins validate runs against the assembled directory.

By default a clean working tree is required; --allow-dirty allows it and adds -dirty to the file name. Shallow clones are rejected outright.
--require-tag requires HEAD to carry exactly an annotated v<version> tag; the release pipeline uses it for packaging.
Each package ships both licenses, with normalized mtime and permissions, sorted by name, and built with zip -X, so the artifact is reproducible;
by default it also validates the assembled Qoder package with qoderclicn, failing when missing; --no-validate skips it
(the CI release pipeline has no qoderclicn, trading the skip for reproducible builds; validate locally before releasing).
Each package keeps only the latest artifact; building a new version deletes the same package's older zip and .sha256.
EOF
}

VALIDATE=1
ALLOW_DIRTY=0
REQUIRE_TAG=0
for arg in "$@"; do
  case "$arg" in
    --no-validate) VALIDATE=0 ;;
    --allow-dirty) ALLOW_DIRTY=1 ;;
    --require-tag) REQUIRE_TAG=1 ;;
    -h|--help) usage; exit 0 ;;
    *) usage >&2; exit 2 ;;
  esac
done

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
cd "$REPO_ROOT"
if [ ! -d "$PLUGIN_ROOT/skills" ] || [ ! -d "$PLUGIN_ROOT/rules" ]; then
  echo "invalid plugin directory: $PLUGIN_ROOT" >&2
  exit 1
fi

for tool in git python3 node zip; do
  command -v "$tool" >/dev/null 2>&1 || {
    echo "missing command: $tool" >&2
    exit 1
  }
done

COMMIT="$(git rev-parse --short HEAD 2>/dev/null)" || {
  echo "cannot read commit id: not a git repository or no commits yet" >&2
  exit 1
}
if [ "$(git rev-parse --is-shallow-repository 2>/dev/null || echo false)" = "true" ]; then
  echo "a shallow clone cannot reliably reference tags: run git fetch --unshallow first" >&2
  exit 1
fi

VERSION="$(python3 - "$REPO_ROOT" <<'PY'
import json, re, sys
from pathlib import Path

root = Path(sys.argv[1])
manifest_paths = json.loads(
    (root / "scripts/version-manifests.json").read_text(encoding="utf-8")
)["versionFiles"]
paths = {
    relative: root / relative
    for relative in manifest_paths
    if relative != "package-lock.json" and not relative.startswith("plugin/npm/")
}
versions = {name: json.loads(path.read_text(encoding="utf-8")).get("version") for name, path in paths.items()}
for name, version in versions.items():
    if not re.fullmatch(r"\d+\.\d+\.\d+", str(version or "")):
        sys.exit(f"{name} version is not X.Y.Z: {version!r}")
if len(set(versions.values())) != 1:
    sys.exit(f"version mismatch: {versions}")
print(next(iter(versions.values())))
PY
)"

if [ "$REQUIRE_TAG" -eq 1 ]; then
  TAG="$(git describe --exact-match --tags HEAD 2>/dev/null || true)"
  if [ "$TAG" != "v$VERSION" ]; then
    echo "--require-tag: HEAD tag is '${TAG:-none}', expected v$VERSION" >&2
    exit 1
  fi
  TAG_TYPE="$(git cat-file -t "refs/tags/$TAG" 2>/dev/null || true)"
  if [ "$TAG_TYPE" != "tag" ]; then
    # actions/checkout rewrites an annotated tag into a lightweight tag when checking out by tag ref; re-query the remote tag object.
    REMOTE_TAG_ID="$(git ls-remote origin "refs/tags/$TAG" 2>/dev/null | awk '{print $1}')"
    REMOTE_TAG_TYPE=""
    if [ -n "$REMOTE_TAG_ID" ]; then
      REMOTE_TAG_TYPE="$(git cat-file -t "$REMOTE_TAG_ID" 2>/dev/null || true)"
    fi
    if [ "$REMOTE_TAG_TYPE" != "tag" ]; then
      echo "--require-tag: $TAG is not an annotated tag; use git tag -a per docs/release.md" >&2
      exit 1
    fi
  fi
fi

DIRTY="$(git status --porcelain --untracked-files=normal || true)"
SUFFIX=""
if [ -n "$DIRTY" ]; then
  if [ "$ALLOW_DIRTY" -ne 1 ]; then
    echo "the working tree has uncommitted changes: commit first, or explicitly use --allow-dirty to package" >&2
    exit 1
  fi
  SUFFIX="-dirty"
  echo "the working tree has uncommitted changes; the file name is marked -dirty" >&2
fi

verify_zip() {
  local name="$1" path="$2"
  python3 - "$name" "$path" "$VERSION" <<'PY'
import json, sys, zipfile

name, path, version = sys.argv[1], sys.argv[2], sys.argv[3]
required = {
    "qoder": [".qoder-plugin/plugin.json", "hooks/hooks.json", "rules/global-agent-behavior-constraints.md",
              "scripts/inject-constraints.js", "scripts/inject-clock.js", "assets/logo.svg"],
    "dsh": ["package.json", "plugins/dsh/cordis.patch.yml", "plugins/dsh/src/index.js",
            "icon.svg", "locale/en.json", "locale/zh.json",
            "docs/DETAIL.md", "docs/DETAIL.zh.md", "docs/preview.svg",
            "rules/global-agent-behavior-constraints.md"],
}[name] + ["LICENSE", "LICENSE-CC-BY-4.0.txt", "LICENSE-MIT.txt", "THIRD-PARTY-NOTICES.md"]

with zipfile.ZipFile(path) as zf:
    infos = zf.infolist()
    names = zf.namelist()
    manifest = {
        "qoder": ".qoder-plugin/plugin.json",
        "dsh": "package.json",
    }[name]
    embedded_version = json.loads(zf.read(manifest)).get("version") if manifest in names else None

problems = []
for item in required:
    if item not in names:
        problems.append(f"missing {item}")
if embedded_version != version:
    problems.append(f"embedded version {embedded_version!r} does not match {version}")
skills = [entry for entry in names if entry.count("/") == 2 and entry.endswith("/SKILL.md")]
if len(skills) != 17:
    problems.append(f"skill count is {len(skills)}, expected 17")
for info in infos:
    mode = (info.external_attr >> 16) & 0o170000
    if mode == 0o120000:
        problems.append(f"contains an unresolved symlink: {info.filename}")
    if info.filename.endswith(".pyc") or "__pycache__" in info.filename:
        problems.append(f"contains Python cache: {info.filename}")

allowed = {
    "qoder": (".qoder-plugin/", "hooks/", "rules/", "skills/", "commands/", "scripts/", "assets/", "README.md", "LICENSE", "THIRD-PARTY-NOTICES.md"),
    "dsh": ("package.json", "plugins/dsh/", "skills/", "rules/", "locale/", "docs/", "icon.svg", "README.md", "LICENSE", "THIRD-PARTY-NOTICES.md"),
}[name]
for entry in names:
    permitted = any(entry == prefix or entry.startswith(prefix) for prefix in allowed)
    if not permitted and entry.endswith("/"):
        permitted = any(prefix.startswith(entry) for prefix in allowed)
    if not permitted:
        problems.append(f"content not belonging to this package: {entry}")
    if "/test_" in entry or entry.endswith(".test.mjs") or "__pycache__" in entry:
        problems.append(f"contains development tests: {entry}")
if problems:
    sys.exit("zip structure validation failed:\n- " + "\n- ".join(problems))
  print(f"{name}: zip structure validation passed ({len(names)} entries)")
PY
}

retain() {
  local name="$1" old first=1
  while IFS= read -r old; do
    [ -n "$old" ] || continue
    if [ "$first" -eq 1 ]; then
      first=0
      continue
    fi
    rm -f "$old" "${old%.zip}.sha256"
    echo "deleted older artifact: $(basename "$old")" >&2
  done < <(ls -1t "$REPO_ROOT"/global-agent-behavior-constraints-"$name"-*.zip 2>/dev/null || true)
}

# When self-check fails, the EXIT trap does not run inside the function scope and local variables are already gone; use global variables to carry the temporary directories.
STAGE_DIR=""
BUILD_DIR=""

cleanup_dirs() {
  rm -rf "${STAGE_DIR:-}" "${BUILD_DIR:-}"
}

trap cleanup_dirs EXIT

build_one() {
  local name="$1" zip out sums
  STAGE_DIR="$(mktemp -d)"
  BUILD_DIR="$(mktemp -d)"

  bash scripts/materialize.sh "$name" "$STAGE_DIR/pkg" >/dev/null

  zip="$BUILD_DIR/out.zip"
  find "$STAGE_DIR/pkg" -type d -exec chmod 755 {} +
  find "$STAGE_DIR/pkg" -type f -exec chmod 644 {} +
  find "$STAGE_DIR/pkg" -exec touch -t 198001010000 {} +
  (
    cd "$STAGE_DIR/pkg"
    find . -mindepth 1 -type f \
      ! -name '.DS_Store' ! -path '*/__pycache__/*' ! -name '*.pyc' \
      -print | sed 's|^\./||' | LC_ALL=C sort | zip -X -q "$zip" -@
  )

  verify_zip "$name" "$zip"

  if [ "$VALIDATE" -eq 1 ] && [ "$name" = "qoder" ]; then
    if ! command -v qoderclicn >/dev/null 2>&1; then
      echo "plugin validation failed: qoderclicn not found; install it and retry, or explicitly use --no-validate to skip" >&2
      exit 1
    fi
    qoderclicn plugins validate "$STAGE_DIR/pkg"
  fi

  out="$REPO_ROOT/global-agent-behavior-constraints-$name-$VERSION$SUFFIX.zip"
  sums="${out%.zip}.sha256"
  mv "$zip" "$out"
  if command -v sha256sum >/dev/null 2>&1; then
    (cd "$REPO_ROOT" && sha256sum "$(basename "$out")") > "$sums"
  else
    (cd "$REPO_ROOT" && shasum -a 256 "$(basename "$out")") > "$sums"
  fi
  echo "generated $(basename "$out") and $(basename "$sums")"

  rm -rf "$STAGE_DIR" "$BUILD_DIR"
  STAGE_DIR=""
  BUILD_DIR=""
  retain "$name"
}

for package in qoder dsh; do
  build_one "$package"
done

echo "version $VERSION (commit $COMMIT); both packages generated in $REPO_ROOT"
