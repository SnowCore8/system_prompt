#!/usr/bin/env python3
"""Agent Skills and Qoder skill contract checks.

Checks the official Qoder constraints on name and description, the four-section structure from input requirements to boundaries and error handling, the SKILL.md line limit, and one-level relative links to references/scripts/assets.
Written with the standard-library unittest:
    python3 -B -m unittest discover -s tests/skill -p 'test_*.py'
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
PLUGIN = REPO / "plugin"
SKILLS = PLUGIN / "skills"
NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
MAX_NAME = 64
MAX_DESCRIPTION = 300
MIN_DESCRIPTION = 50
MAX_SKILL_LINES = 500
REQUIRED_SECTIONS = (
    "## Input requirements",
    "## Execution steps",
    "## Output format",
    "## Boundaries and error handling",
)


def skill_files() -> list[Path]:
    return sorted(SKILLS.glob("*/SKILL.md"))


def parse(path: Path) -> tuple[dict[str, str], str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text
    meta: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if not line.strip():
            continue
        key, separator, value = line.partition(":")
        if separator:
            meta[key.strip()] = value.strip()
    return meta, text[end + 5:]


class SkillContractTest(unittest.TestCase):
    def test_name_matches_directory(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                meta, _ = parse(path)
                self.assertEqual(meta.get("name"), path.parent.name)

    def test_name_follows_official_format(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                meta, _ = parse(path)
                name = meta.get("name", "")
                self.assertTrue(1 <= len(name) <= MAX_NAME, "name length must be 1–64 characters")
                self.assertRegex(name, NAME, "name allows only lowercase letters, digits, and hyphens")

    def test_frontmatter_only_name_and_description(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                meta, _ = parse(path)
                self.assertEqual(set(meta), {"name", "description"}, "frontmatter must keep only name and description")

    def test_description_present_and_bounded(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                meta, _ = parse(path)
                description = meta.get("description", "")
                self.assertTrue(description, "description must not be empty")
                self.assertGreaterEqual(len(description), MIN_DESCRIPTION, "description is shorter than 50 characters")
                self.assertLessEqual(len(description), MAX_DESCRIPTION, "description exceeds 300 characters")
                self.assertRegex(description, r"Not used for|Not for", "description lacks an exclusion boundary")

    def test_required_sections_in_order(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                _, body = parse(path)
                headings = [line for line in body.splitlines() if line.startswith("## ")]
                self.assertEqual(
                    headings[: len(REQUIRED_SECTIONS)],
                    list(REQUIRED_SECTIONS),
                    "SKILL.md must be organized as Input requirements, Execution steps, Output format, Boundaries and error handling",
                )

    def test_descriptions_are_distinct(self) -> None:
        descriptions = [parse(path)[0].get("description", "") for path in skill_files()]
        self.assertEqual(len(descriptions), len(set(descriptions)), "descriptions must be distinct")

    def test_body_within_line_limit(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                _, body = parse(path)
                self.assertTrue(body.strip(), "the SKILL.md body must not be empty")
                self.assertLessEqual(len(body.splitlines()), MAX_SKILL_LINES, "SKILL.md exceeds 500 lines")

    def test_reference_links_are_one_level_and_exist(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                _, body = parse(path)
                for target in LINK.findall(body):
                    self.assertRegex(
                        target,
                        r"^(?:references/[^/]+\.md|scripts/[^/]+|assets/[^/]+)$",
                        "skill resources must use one-level relative paths",
                    )
                    self.assertTrue((path.parent / target).is_file(), f"missing referenced file {target}")

    def test_all_reference_files_are_linked(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                _, body = parse(path)
                linked = set(LINK.findall(body))
                actual = {
                    f"references/{item.name}"
                    for item in sorted((path.parent / "references").glob("*.md"))
                }
                self.assertEqual(sorted(actual - linked), [], "there are references not linked from SKILL.md")


if __name__ == "__main__":
    unittest.main()
