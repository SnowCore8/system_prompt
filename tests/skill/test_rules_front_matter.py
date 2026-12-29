#!/usr/bin/env python3
"""Front matter contract checks for the project manager digital human rules.

The source project manager digital human rules stays headerless; only the Qoder rules whose header the host parses take their header from scripts/rules-front-matter/.
The rules/ inside the DSH package use the headerless body.
Written with the standard-library unittest:
    python3 -B -m unittest discover -s tests/skill -p 'test_*.py'
"""

from __future__ import annotations

import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
RULES = REPO / "plugin" / "rules" / "project-manager-digital-human.md"
FRONT_MATTER = REPO / "scripts" / "rules-front-matter"
RULE_FIELDS = {"description", "trigger", "alwaysApply", "glob", "paths"}


def parse_front_matter(path: Path) -> dict[str, str]:
    """Parse a header snippet containing only front matter and return the field mapping."""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise AssertionError(f"{path.name} does not start with ---")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise AssertionError(f"{path.name} is missing the closing ---")
    block = text[4:end]
    fields: dict[str, str] = {}
    for line in block.splitlines():
        if not line.strip():
            continue
        key, separator, value = line.partition(":")
        if not separator:
            raise AssertionError(f"{path.name} contains an invalid line: {line}")
        fields[key.strip()] = value.strip()
    return fields


class RulesFrontMatterTest(unittest.TestCase):
    def test_source_charter_has_no_front_matter(self) -> None:
        text = RULES.read_text(encoding="utf-8")
        self.assertFalse(text.startswith("---\n"), "the source project manager digital human rules must stay headerless; the header is prepended only by the assembly script")

    def test_qoder_front_matter(self) -> None:
        fields = parse_front_matter(FRONT_MATTER / "qoder.yml")
        self.assertNotIn("name", fields, "the Qoder rules document must not define name")
        self.assertTrue(set(fields) <= RULE_FIELDS, "qoder.yml contains non-official fields")
        self.assertEqual(fields.get("trigger"), "always_on")
        self.assertEqual(fields.get("alwaysApply"), "true")
        self.assertTrue(fields.get("description"))

    def test_only_parsed_entries_have_front_matter(self) -> None:
        names = sorted(path.name for path in FRONT_MATTER.glob("*.yml"))
        self.assertEqual(names, ["qoder.yml"], "only the Qoder rules should have a prepended header")

    def test_snippets_are_header_only(self) -> None:
        for name in ("qoder.yml",):
            text = (FRONT_MATTER / name).read_text(encoding="utf-8")
            self.assertTrue(text.endswith("---\n"), f"{name} must end with the closing ---")
            self.assertNotIn("\r", text, f"{name} must use LF")
            self.assertNotIn("# ", text, f"{name} must not contain body text")


if __name__ == "__main__":
    unittest.main()
