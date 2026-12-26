#!/usr/bin/env python3
"""Consistency check between the rules body and the skill directories.

The always-on rules must name every skill shipped with this repository, so the agent does not confuse them with similar skills from other plugins.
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
SKILLS = PLUGIN / "skills"
NAME = re.compile(r"^[a-z][a-z0-9-]*$")
INDEX_ROW = re.compile(r"^\| `([a-z][a-z0-9-]*)` \|", re.M)


def skill_names() -> set[str]:
    return {path.parent.name for path in SKILLS.glob("*/SKILL.md")}


class RulesSkillIndexTest(unittest.TestCase):
    def test_skill_index_matches_skill_directories(self) -> None:
        text = RULES.read_text(encoding="utf-8")
        start = text.find("### Skill index")
        self.assertNotEqual(start, -1, "the rules body is missing the skill index")
        section = text[start:]
        end = section.find("\n## ", 8)
        if end != -1:
            section = section[:end]
        named = set(INDEX_ROW.findall(section))
        self.assertEqual(named, skill_names(), "the rules skill index does not match the actual skill directories")

    def test_skill_names_are_well_formed(self) -> None:
        malformed = sorted(name for name in skill_names() if not NAME.fullmatch(name))
        self.assertEqual(malformed, [], "skill directory names do not follow the lowercase-hyphen format")


if __name__ == "__main__":
    unittest.main()
