#!/usr/bin/env python3
"""派生索引必须列出全部 skill。

用标准库 unittest 编写：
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
REFERENCE = re.compile(r"`([a-z][a-z0-9-]*)`")


def skill_names() -> set[str]:
    return {path.parent.name for path in SKILLS.glob("*/SKILL.md")}


class DerivedIndexTest(unittest.TestCase):
    def test_every_skill_is_listed(self) -> None:
        names = skill_names()
        for path in INDEXES:
            with self.subTest(index=path.name):
                listed = set(REFERENCE.findall(path.read_text(encoding="utf-8")))
                missing = sorted(names - listed)
                self.assertEqual(missing, [], f"{path.name} 未列出这些 skill")


if __name__ == "__main__":
    unittest.main()
