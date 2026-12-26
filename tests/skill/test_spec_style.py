#!/usr/bin/env python3
"""Official field contracts for rules and commands, plus legacy template cleanup checks.

Source rules stay headerless; the Qoder header uses only official rules fields; command frontmatter uses only Qoder command fields;
the three component types no longer keep the repository-specific positioning, core rules, acceptance, and uncertainty handling templates.
Written with the standard-library unittest:
    python3 -B -m unittest discover -s tests/skill -p 'test_*.py'
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
PLUGIN = REPO / "plugin"
RULES = PLUGIN / "rules" / "global-agent-behavior-constraints.md"
QODER = REPO / "scripts" / "rules-front-matter" / "qoder.yml"
COMMAND = PLUGIN / "shared" / "commands" / "constraints-check.md"
SKILLS = sorted((PLUGIN / "skills").glob("*/SKILL.md"))
REFERENCES = sorted((PLUGIN / "skills").glob("*/references/*.md"))
RULE_FIELDS = {"description", "trigger", "alwaysApply", "glob", "paths"}
COMMAND_FIELDS = {"name", "description"}
# Kept on purpose: these are the legacy Chinese template headings this test guards against,
# so they must stay in Chinese to detect regressions to the old format.
LEGACY_HEADINGS = (
    re.compile(r"^\*\*定位\*\*：", re.M),
    re.compile(r"^## 何时使用$", re.M),
    re.compile(r"^## 核心规则$", re.M),
    re.compile(r"^## 验收$", re.M),
    re.compile(r"^### 验收$", re.M),
    re.compile(r"^## 不确定性处理$", re.M),
    re.compile(r"^### 不确定性处理$", re.M),
    re.compile(r"^适用场景：", re.M),
    re.compile(r"成功判据是"),
)
EXTERNAL_FORMAT = {
    "CHANGELOG.md",
    "plugin/THIRD-PARTY-NOTICES.md",
    "plugin/docs/DETAIL.md",
    "plugin/docs/DETAIL.zh.md",
    ".github/PULL_REQUEST_TEMPLATE.md",
}
SKIP_DIRS = {".git", ".venv", "node_modules", ".dsh", ".qoder"}


def markdown_files() -> list[Path]:
    files = []
    for path in sorted(REPO.rglob("*.md")):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        rel = path.relative_to(REPO).as_posix()
        if rel in EXTERNAL_FORMAT:
            continue
        files.append(path)
    return files


def parse_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}
    fields: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if not line.strip():
            continue
        key, separator, value = line.partition(":")
        if separator:
            fields[key.strip()] = value.strip()
    return fields


class ComponentContractTest(unittest.TestCase):
    def test_source_rules_headerless_and_bounded(self) -> None:
        text = RULES.read_text(encoding="utf-8")
        self.assertFalse(text.startswith("---\n"), "source rules must stay headerless")
        self.assertLessEqual(len(text.encode("utf-8")), 131072, "source rules exceed 128 KiB")

    def test_qoder_rules_fields_are_official(self) -> None:
        fields = parse_frontmatter(QODER)
        self.assertNotIn("name", fields, "the Qoder rules document must not define name")
        self.assertTrue(set(fields) <= RULE_FIELDS, "qoder.yml contains non-official fields")
        self.assertEqual(fields.get("trigger"), "always_on")
        self.assertEqual(fields.get("alwaysApply"), "true")
        self.assertTrue(fields.get("description"))

    def test_command_frontmatter_is_official(self) -> None:
        fields = parse_frontmatter(COMMAND)
        self.assertTrue(set(fields) <= COMMAND_FIELDS, "command frontmatter contains fields undefined in the Qoder documentation")
        self.assertTrue(fields.get("description"), "command description is required")
        if "name" in fields:
            self.assertTrue(fields["name"], "command name must not be empty")

    def test_no_legacy_template_in_markdown(self) -> None:
        for path in markdown_files():
            text = path.read_text(encoding="utf-8")
            for pattern in LEGACY_HEADINGS:
                with self.subTest(doc=path.relative_to(REPO), pattern=pattern.pattern):
                    self.assertIsNone(pattern.search(text), "still contains the repository-specific template")


if __name__ == "__main__":
    unittest.main()
