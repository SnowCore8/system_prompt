#!/usr/bin/env python3
"""平台全局智能体行为约束 front matter 契约校验。

源全局智能体行为约束保持无头；只有宿主解析表头的 Qoder rules 从 scripts/rules-front-matter/ 取得表头。
DSH 包内 rules/ 使用无头正文。
用标准库 unittest 编写：
    python3 -B -m unittest discover -s tests/skill -p 'test_*.py'
"""

from __future__ import annotations

import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
RULES = REPO / "plugin" / "rules" / "global-agent-behavior-constraints.md"
FRONT_MATTER = REPO / "scripts" / "rules-front-matter"
RULE_FIELDS = {"description", "trigger", "alwaysApply", "glob", "paths"}


def parse_front_matter(path: Path) -> dict[str, str]:
    """解析只含 front matter 的表头片段，返回字段映射。"""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise AssertionError(f"{path.name} 不以 --- 开头")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise AssertionError(f"{path.name} 缺少结束 ---")
    block = text[4:end]
    fields: dict[str, str] = {}
    for line in block.splitlines():
        if not line.strip():
            continue
        key, separator, value = line.partition(":")
        if not separator:
            raise AssertionError(f"{path.name} 含非法行: {line}")
        fields[key.strip()] = value.strip()
    return fields


class RulesFrontMatterTest(unittest.TestCase):
    def test_source_charter_has_no_front_matter(self) -> None:
        text = RULES.read_text(encoding="utf-8")
        self.assertFalse(text.startswith("---\n"), "源全局智能体行为约束应保持无头，表头只由组装脚本前置")

    def test_qoder_front_matter(self) -> None:
        fields = parse_front_matter(FRONT_MATTER / "qoder.yml")
        self.assertNotIn("name", fields, "Qoder rules 文档未定义 name")
        self.assertTrue(set(fields) <= RULE_FIELDS, "qoder.yml 含非官方字段")
        self.assertEqual(fields.get("trigger"), "always_on")
        self.assertEqual(fields.get("alwaysApply"), "true")
        self.assertTrue(fields.get("description"))

    def test_only_parsed_entries_have_front_matter(self) -> None:
        names = sorted(path.name for path in FRONT_MATTER.glob("*.yml"))
        self.assertEqual(names, ["qoder.yml"], "只有 Qoder rules 应前置表头")

    def test_snippets_are_header_only(self) -> None:
        for name in ("qoder.yml",):
            text = (FRONT_MATTER / name).read_text(encoding="utf-8")
            self.assertTrue(text.endswith("---\n"), f"{name} 应以结束 --- 收尾")
            self.assertNotIn("\r", text, f"{name} 应使用 LF")
            self.assertNotIn("# ", text, f"{name} 不应包含正文")


if __name__ == "__main__":
    unittest.main()
