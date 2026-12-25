#!/usr/bin/env python3
"""规则正文与 skill 目录的一致性校验。

常驻规则必须点名本仓库配套的全部 skill，避免智能体把它与其他插件的同类 skill 混淆。
用标准库 unittest 编写：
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
        start = text.find("### skill 索引")
        self.assertNotEqual(start, -1, "规则正文缺少 skill 索引")
        section = text[start:]
        end = section.find("\n## ", 8)
        if end != -1:
            section = section[:end]
        named = set(INDEX_ROW.findall(section))
        self.assertEqual(named, skill_names(), "规则 skill 索引与实际 skill 目录不一致")

    def test_skill_names_are_well_formed(self) -> None:
        malformed = sorted(name for name in skill_names() if not NAME.fullmatch(name))
        self.assertEqual(malformed, [], "skill 目录名不符合小写连字符格式")


if __name__ == "__main__":
    unittest.main()
