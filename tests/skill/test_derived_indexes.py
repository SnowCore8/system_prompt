#!/usr/bin/env python3
"""Derived indexes must list every skill.

Written with the standard-library unittest:
    python3 -B -m unittest discover -s tests/skill -p 'test_*.py'
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SKILLS = REPO / "plugin" / "skills"
INDEXES = (
    REPO / "docs" / "prompt-inventory.md",
    REPO / "docs" / "content-map.md",
)
INDEX_ROW = re.compile(r"^\| `([a-z][a-z0-9-]*)` \|", re.M)


def skill_names() -> set[str]:
    return {path.parent.name for path in SKILLS.glob("*/SKILL.md")}


class DerivedIndexTest(unittest.TestCase):
    def test_indexes_match_skills_exactly(self) -> None:
        names = skill_names()
        for path in INDEXES:
            with self.subTest(index=path.name):
                listed = set(INDEX_ROW.findall(path.read_text(encoding="utf-8")))
                self.assertEqual(listed, names, f"the skill list in {path.name} does not match the directories")


if __name__ == "__main__":
    unittest.main()
