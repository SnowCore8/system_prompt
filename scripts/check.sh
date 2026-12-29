#!/usr/bin/env bash
# Full validation: Markdown, skill, hook and DSH tests, JS lint/format and coverage, shellcheck, ruff, JSON, sensitive files, zero symlinks and assembly, both-side package manifests and resource validation.
# Deliberately no -e: accumulate all failing items and exit non-zero once, instead of stopping at the first error.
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
  printf 'failed: %s\n' "$*" >&2
  failures=$((failures + 1))
}

skip() {
  skips=$((skips + 1))
  printf 'skipped: %s\n' "$*" >&2
}

check_rules_entry() {
  local platform="$1" file="$2" snippet lines expected actual body
  snippet="scripts/rules-front-matter/$platform.yml"
  lines="$(wc -l < "$snippet" | tr -d '[:space:]')"
  expected="$(cat "$snippet")"
  actual="$(head -n "$lines" "$file")"
  if [ "$actual" != "$expected" ]; then
    fail "$file is missing the $platform front matter"
  fi
  expected="$(cat plugin/rules/project-manager-digital-human.md)"
  body="$(tail -n +$((lines + 1)) "$file")"
  if [ "$body" != "$expected" ]; then
    fail "$file body does not match plugin/rules/project-manager-digital-human.md"
  fi
}

check_rules_body() {
  local file="$1" expected actual
  expected="$(cat plugin/rules/project-manager-digital-human.md)"
  actual="$(cat "$file")"
  if [ "$actual" != "$expected" ]; then
    fail "$file must be a headerless body matching plugin/rules/project-manager-digital-human.md"
  fi
}

command -v python3 >/dev/null 2>&1 || {
  echo "python3 not found" >&2
  exit 2
}
command -v node >/dev/null 2>&1 || {
  echo "node not found" >&2
  exit 2
}
command -v npm >/dev/null 2>&1 || {
  echo "npm not found" >&2
  exit 2
}
if [ ! -x node_modules/.bin/biome ] || [ ! -x node_modules/.bin/c8 ]; then
  echo "JS dev dependencies missing; run npm ci first" >&2
  exit 2
fi
git rev-parse --is-inside-work-tree >/dev/null 2>&1 || {
  echo "must run inside a git repository" >&2
  exit 2
}
python3 -c 'import markdown_it' >/dev/null 2>&1 || {
  echo "markdown-it-py missing; run python3 -m pip install -r requirements-dev.txt first" >&2
  exit 2
}
python3 -m ruff --version >/dev/null 2>&1 || {
  echo "ruff missing; run python3 -m pip install -r requirements-dev.txt first" >&2
  exit 2
}
python3 -c 'import coverage' >/dev/null 2>&1 || {
  echo "coverage missing; run python3 -m pip install -r requirements-dev.txt first" >&2
  exit 2
}
python3 -m pip_audit --version >/dev/null 2>&1 || {
  echo "pip-audit missing; run python3 -m pip install -r requirements-dev.txt first" >&2
  exit 2
}

echo "== always-on project manager rules size =="
rules_file="plugin/rules/project-manager-digital-human.md"
rules_limit=131072
if [ ! -f "$rules_file" ]; then
  fail "missing always-on project manager rules body: $rules_file"
else
  rules_bytes="$(wc -c < "$rules_file" | tr -d '[:space:]')"
  if [ -z "$rules_bytes" ]; then
    fail "cannot measure always-on project manager rules body size: $rules_file"
  elif [ "$rules_bytes" -gt "$rules_limit" ]; then
    fail "$rules_file: ${rules_bytes} bytes, exceeds the 128 KiB hard limit; extract details by topic into the corresponding skill's references"
  else
    echo "$rules_file: ${rules_bytes} bytes"
  fi
fi

echo "== Markdown format =="
while IFS= read -r -d '' file; do
  [ -e "$file" ] || continue
  if ! output="$(python3 "$MDCHECK_DIR/check.py" --strict "$file" 2>&1)"; then
    printf '%s\n' "$output"
    fail "$file"
  fi
done < <(git ls-files --cached --others --exclude-standard -z '*.md')

echo "== skill tests =="
python3 -B -m unittest discover -s tests/skill -p 'test_*.py' || fail "skill tests"

echo "== JS lint and format =="
npm run --silent check:js || fail "JS lint and format"

echo "== JS tests and coverage =="
npm run --silent coverage:js || fail "JS tests and coverage"
rm -rf coverage

echo "== shellcheck =="
if command -v shellcheck >/dev/null 2>&1; then
  shellcheck scripts/dist.sh scripts/check.sh scripts/assemble.sh scripts/materialize.sh scripts/install-local.sh || fail "shellcheck"
else
  skip "shellcheck not installed"
fi

echo "== embedded Python syntax =="
if ! python3 - scripts <<'PY'
import ast
import sys
from pathlib import Path

errors = 0
for script in sorted(Path(sys.argv[1]).glob("*.sh")):
    lines = script.read_text(encoding="utf-8").split("\n")
    i = 0
    while i < len(lines):
        if "<<'PY'" in lines[i]:
            j = i + 1
            block = []
            while j < len(lines) and lines[j].strip() != "PY":
                block.append(lines[j])
                j += 1
            try:
                ast.parse("\n".join(block))
            except SyntaxError as exc:
                print(f"{script}:{i + 1}: SyntaxError at embedded line {exc.lineno}: {exc.msg}", file=sys.stderr)
                errors += 1
            i = j
        i += 1
if errors:
    sys.exit(1)
PY
then
  fail "embedded Python syntax"
fi

echo "== Python lint =="
python3 -m ruff check . || fail "ruff"

echo "== dependency audit =="
audit_cache="$(mktemp -d)"
python3 -m pip_audit --cache-dir "$audit_cache" -r requirements-dev.txt || fail "pip-audit"
rm -rf "$audit_cache"

echo "== coverage =="
cov_cfg="$(mktemp)"
printf '[run]\nbranch = true\nparallel = true\nsource = %s/scripts/mdcheck\ndata_file = %s/.coverage\ndisable_warnings = no-data-collected\n' \
  "$REPO_ROOT" "$REPO_ROOT" > "$cov_cfg"
  COVERAGE_PROCESS_START="$cov_cfg" python3 -B -m coverage run --rcfile="$cov_cfg" -m unittest discover -s tests/mdcheck -p 'test_*.py' || fail "coverage mdcheck tests"
python3 -m coverage combine --rcfile="$cov_cfg" >/dev/null 2>&1 || fail "coverage combine"
python3 -m coverage report --rcfile="$cov_cfg" --fail-under=90 || fail "coverage below 90%"
rm -f "$cov_cfg" .coverage .coverage.*

echo "== JSON =="
while IFS= read -r -d '' file; do
  python3 -m json.tool "$file" >/dev/null 2>&1 || fail "invalid JSON: $file"
done < <(git ls-files --cached --others --exclude-standard -z '*.json')

echo "== sensitive files =="
for ignored in .env .env.local .env.production .env.development .env.test \
  .qoder/settings.local.json; do
  git check-ignore -q --no-index "$ignored" || fail "sensitive path not ignored: $ignored"
done
if git grep -n -I -E '-----BEGIN (RSA |EC |OPENSSH |PGP )?PRIVATE KEY-----' -- \
  '*.py' '*.sh' '*.json' '*.yml' '*.yaml' '*.mjs' '*.js' '*.md' '*.txt' >/dev/null 2>&1; then
  fail "suspected private key content committed"
fi
sensitive_tracked="$(git ls-files | grep -E '(^|/)\.env($|\.)|(^|/)(credentials|secret)\.[^/]+$|\.(pem|key|p12|pfx|sql|sqlite|sqlite3|db|dump)$|\.secret$' | grep -vE '(^|/)\.env\.example$' || true)"
if [ -n "$sensitive_tracked" ]; then
  printf '%s\n' "$sensitive_tracked" >&2
  fail "repository tracks sensitive files"
fi

echo "== symlinks =="
tracked_links="$(git ls-files -s | awk '$1=="120000"{print $4}')"
if [ -n "$tracked_links" ]; then
  printf '%s\n' "$tracked_links" >&2
  fail "repository still tracks symlinks; entries should be assembled by scripts/assemble.sh and scripts/materialize.sh"
fi

echo "== assembly =="
bash scripts/assemble.sh --check || fail "dev assembly check"
[ -f plugin/rules/project-manager-digital-human.md ] || fail "missing project manager rules body plugin/rules/project-manager-digital-human.md"
[ -s AGENTS.md ] || fail "missing agent project instructions AGENTS.md"
if [ -L AGENTS.md ]; then
  fail "AGENTS.md must be a real file, not a symlink"
fi
[ -f CONTRIBUTING.md ] || fail "missing human contribution guide CONTRIBUTING.md"
echo "== plugin manifests =="
staged="$(mktemp -d)"
trap 'rm -rf "$staged"' EXIT
if ! bash scripts/materialize.sh qoder "$staged/qoder" >/dev/null; then
  fail "assemble Qoder package"
fi
if ! bash scripts/materialize.sh dsh "$staged/dsh" >/dev/null; then
  fail "assemble DSH package"
fi
check_rules_entry qoder "$staged/qoder/rules/project-manager-digital-human.md"
check_rules_body "$staged/dsh/rules/project-manager-digital-human.md"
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
        problems.append(f"{name} manifest version is not X.Y.Z")
if len(set(versions.values())) != 1:
    problems.append(f"release package version mismatch: {versions}")
for path in qdir.rglob("*"):
    if path.is_symlink():
        problems.append(f"Qoder package contains a symlink: {path.relative_to(qdir)}")
if not (qdir / str(qoder.get("hooks", ""))).is_file():
    problems.append("the Qoder plugin hooks path does not exist")
if not (qdir / str(qoder.get("skills", ""))).is_dir():
    problems.append("the Qoder plugin skills path does not exist")
if not (qdir / "rules" / "project-manager-digital-human.md").is_file():
    problems.append("Qoder package is missing rules/project-manager-digital-human.md")
if qoder.get("rules") != "./rules/":
    problems.append("the Qoder plugin does not declare the rules component")
if not isinstance(qoder.get("category"), str) or not qoder["category"].strip():
    problems.append("the Qoder plugin is missing category")
tags = qoder.get("tags")
if not isinstance(tags, list) or not tags or any(not isinstance(tag, str) or not tag.strip() for tag in tags):
    problems.append("the Qoder plugin tags are invalid")
logo = qoder.get("logo")
logo_path = qdir / str(logo or "")
if not isinstance(logo, str) or not logo.startswith("./") or ".." in logo.split("/") or not logo_path.is_file():
    problems.append("the Qoder plugin logo path does not exist")
elif logo_path.is_file():
    try:
        ElementTree.fromstring(logo_path.read_text(encoding="utf-8"))
    except ElementTree.ParseError as error:
        problems.append(f"the Qoder plugin logo is not valid XML: {error}")
    for marker in ("<script", "<text", "<foreignObject", "<style", "<image", " onload="):
        if marker in logo_path.read_text(encoding="utf-8"):
            problems.append(f"the Qoder plugin logo contains the disallowed {marker}")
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
            problems.append(f"a file referenced by the Qoder hooks does not exist: {ref}")
for command_name, command in (qoder.get("commands") or {}).items():
    source = command.get("source") if isinstance(command, dict) else None
    if not source or not (qdir / str(source)).is_file():
        problems.append(f"the source path of the Qoder command {command_name} does not exist")
if not (qdir / "scripts").is_dir():
    problems.append("Qoder package is missing scripts/")
if list((qdir / "scripts").glob("test_*")):
    problems.append("Qoder package contains development tests")
bundle = (dsh.get("dsh") or {}).get("bundle") or {}
patch_path = bundle.get("patch")
if not patch_path or not (plugin_root / patch_path).is_file():
    problems.append("the DSH bundle patch path does not exist")
if not (plugin_root / str(dsh.get("main", ""))).is_file():
    problems.append("the DSH bundle main entry does not exist")
exports = dsh.get("exports") or {}
if exports.get(".") != "./plugins/dsh/src/index.js":
    problems.append("the DSH bundle exports['.'] does not point to the entry")
if exports.get("./icon") != "./icon.svg":
    problems.append("the DSH bundle is missing the ./icon export")
if exports.get("./locale/*.json") != "./locale/*.json":
    problems.append("the DSH bundle is missing the ./locale/*.json export")
for required in ("plugins/dsh", "locale", "docs/DETAIL.md", "docs/preview.svg", "icon.svg"):
    if required not in (dsh.get("files") or []):
        problems.append(f"the DSH bundle files does not include {required}")
svg_limits = {"icon.svg": (36, 256 * 1024), "docs/preview.svg": (640, 5 * 1024 * 1024)}
for relative, (width, limit) in svg_limits.items():
    asset = plugin_root / relative
    if not asset.is_file():
        problems.append(f"the DSH bundle is missing {relative}")
        continue
    if asset.stat().st_size > limit:
        problems.append(f"DSH bundle {relative} exceeds {limit} bytes")
    svg = asset.read_text(encoding="utf-8")
    try:
        ElementTree.fromstring(svg)
    except ElementTree.ParseError as error:
        problems.append(f"DSH bundle {relative} is not valid XML: {error}")
    if not svg.startswith(f'<svg width="{width}" '):
        problems.append(f"DSH bundle {relative} width is not {width}")
    for marker in ("<script", "<text", "<foreignObject", "<style", "<image", " onload="):
        if marker in svg:
            problems.append(f"DSH bundle {relative} contains the disallowed {marker}")
for language, expected in (("en", "docs/DETAIL.md"),):
    locale_file = plugin_root / "locale" / f"{language}.json"
    if not locale_file.is_file():
        problems.append(f"the DSH bundle is missing locale/{language}.json")
        continue
    try:
        meta = json.loads(locale_file.read_text(encoding="utf-8")).get("meta") or {}
    except json.JSONDecodeError as error:
        problems.append(f"DSH bundle locale/{language}.json is invalid: {error}")
        continue
    for field in ("title", "description"):
        value = meta.get(field)
        if not isinstance(value, str) or not value.strip():
            problems.append(f"DSH bundle locale/{language}.json is missing meta.{field}")
    if meta.get("detail") != expected:
        problems.append(f"DSH bundle locale/{language}.json meta.detail is not {expected}")
    detail = plugin_root / expected
    if not detail.is_file():
        problems.append(f"the DSH bundle is missing {expected}")
        continue
    detail_text = detail.read_text(encoding="utf-8").strip()
    detail_lines = [line.strip() for line in detail_text.splitlines() if line.strip()]
    if not detail_lines:
        problems.append(f"DSH bundle {expected} must not be empty")
    elif not any(not re.fullmatch(r"!\[[^\]]*\]\([^)]+\)", line) for line in detail_lines):
        problems.append(f"DSH bundle {expected} must contain a text overview, not only images")
for relative in ("icon.svg", "locale/en.json",
                 "docs/DETAIL.md", "docs/preview.svg"):
    if not (dsh_dir / relative).is_file():
        problems.append(f"DSH package is missing {relative}")
if len(list((dsh_dir / "skills").glob("*/SKILL.md"))) != 21:
    problems.append("DSH package skill count is not 21")
if not (dsh_dir / "rules" / "project-manager-digital-human.md").is_file():
    problems.append("DSH package is missing rules/project-manager-digital-human.md")
for name, pkg in (("dsh", dsh), ("qoder", npmq)):
    if pkg.get("name") != f"@snowcore8/project-manager-digital-human-{name}":
        problems.append(f"{name} npm package name mismatch")
    if (pkg.get("publishConfig") or {}).get("access") != "public":
        problems.append(f"{name} npm package is missing the public publishConfig")
for suffix in ("*.zip", "*.sha256"):
    if not any(str(item).endswith(suffix) for item in npmq.get("files") or []):
        problems.append(f"qoder npm package files does not include {suffix[2:]}")
if problems:
    sys.exit("; ".join(problems))
PY
then
  fail "plugin manifests"
fi
echo "== plugin validation =="
if command -v qoderclicn >/dev/null 2>&1; then
  _qoder_validate_output=$(qoderclicn plugins validate "$staged/qoder" 2>&1)
  _qoder_validate_exit=$?
  printf '%s\n' "$_qoder_validate_output" | grep -v "Unknown field 'rules'"
  [ "$_qoder_validate_exit" -eq 0 ] || fail "plugin validation"
else
  skip "qoderclicn not installed"
fi
if [ "$failures" -ne 0 ]; then
  echo "validation failed: $failures item(s) (skipped $skips)" >&2
  exit 1
fi
if [ "$skips" -ne 0 ]; then
  echo "all passed (skipped $skips, see notes above)"
else
  echo "all passed"
fi
