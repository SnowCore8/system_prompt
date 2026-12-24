#!/usr/bin/env python3
"""skill 写法契约：frontmatter、正文节序、参考资料链接与去重。

用标准库 unittest 编写：
    python3 -B -m unittest discover -s tests/skill -p 'test_*.py'
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SKILLS = REPO / "skills"
H2 = re.compile(r"^## (.+)$", re.M)
H3 = re.compile(r"^### (.+)$", re.M)
OVERVIEW_BOUNDARY = re.compile(r"^# .+\n+(.+?)\n+## 何时使用", re.M | re.S)
WHY = re.compile(r"防止|避免|导致|否则|失败|错误|风险|漂移|失控|退化|破坏|泄漏|冲突|不一致|不可复现|无法|误")
MAX_DESCRIPTION_BYTES = 1024
ARTICLE = re.compile(r"第 [A-Z]{2,5}-\d+ 条")
CLAUSE = re.compile(r"^[一二三四五六七八九十]+、", re.M)
ITEM = re.compile(r"^（[一二三四五六七八九十]+）", re.M)


def skill_files() -> list[Path]:
    return sorted(SKILLS.glob("*/SKILL.md"))


def body_of(path: Path) -> str:
    parts = path.read_text(encoding="utf-8").split("---", 2)
    return parts[2] if len(parts) == 3 else ""


def frontmatter_of(path: Path) -> dict[str, str]:
    parts = path.read_text(encoding="utf-8").split("---", 2)
    if len(parts) != 3:
        return {}
    meta: dict[str, str] = {}
    for line in parts[1].splitlines():
        match = re.match(r"^([A-Za-z][\w-]*):\s*(.*)$", line)
        if match:
            meta[match.group(1)] = match.group(2).strip()
    return meta


def overview_of(path: Path) -> str:
    match = OVERVIEW_BOUNDARY.search(body_of(path))
    return match.group(1).strip() if match else ""


def paragraphs(text: str) -> set[str]:
    blocks = re.split(r"\n\s*\n", text)
    return {block.strip() for block in blocks if len(block.strip()) > 80}


class SkillsMetaTest(unittest.TestCase):
    def test_name_matches_directory(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                self.assertEqual(frontmatter_of(path).get("name"), path.parent.name)

    def test_frontmatter_only_name_and_description(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                self.assertEqual(set(frontmatter_of(path)), {"name", "description"}, "frontmatter 应只保留 name 与 description")

    def test_description_states_trigger(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                description = frontmatter_of(path).get("description", "")
                self.assertIn("必须加载本 skill", description, "description 缺少「必须加载本 skill」触发条件")
                self.assertTrue(description.endswith("。"), "description 应以句号结束")

    def test_descriptions_are_distinct(self) -> None:
        descriptions = [frontmatter_of(path).get("description", "") for path in skill_files()]
        self.assertEqual(len(descriptions), len(set(descriptions)), "description 不得重复")

    def test_description_size_limit(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                description = frontmatter_of(path).get("description", "")
                self.assertLessEqual(
                    len(description.encode("utf-8")), MAX_DESCRIPTION_BYTES,
                    f"description 超过 {MAX_DESCRIPTION_BYTES} 字节",
                )

    def test_overview_states_failure(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                overview = overview_of(path)
                self.assertTrue(overview, "缺少概述")
                self.assertFalse(
                    overview.startswith(("本 skill 管辖", "本 skill 规定")),
                    "概述不得复述管辖范围",
                )
                self.assertRegex(overview, WHY, "概述应说明防止的失败后果")
                self.assertNotEqual(
                    overview, frontmatter_of(path).get("description", ""),
                    "概述不得复述 description",
                )
                body_lines = {
                    line.strip()
                    for line in body_of(path).splitlines()
                    if line.strip() and line.strip() != overview
                }
                self.assertNotIn(overview, body_lines, "概述不得与正文其他行逐字相同")

    def test_required_sections_in_order(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                titles = H2.findall(body_of(path))
                expected = ["何时使用", "核心规则", "参考资料"]
                optional = ["何时使用", "核心规则", "工作流程", "参考资料"]
                self.assertIn(titles, (expected, optional), "二级标题应为 何时使用 → 核心规则 → 参考资料，或其间插入 工作流程")

    def test_core_rules_have_topic_subsections(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                body = body_of(path)
                section = self._section(body, "核心规则")
                self.assertIsNotNone(section, "缺少 核心规则 节")
                self.assertTrue(H3.findall(section), "核心规则 节内应有主题小节")

    def test_no_article_numbering(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                body = body_of(path)
                self.assertIsNone(ARTICLE.search(body), "正文不得出现条文编号")
                self.assertIsNone(CLAUSE.search(body), "正文不得出现款编号")
                self.assertIsNone(ITEM.search(body), "正文不得出现项编号")
                for reference in (path.parent / "references").glob("*.md"):
                    text = reference.read_text(encoding="utf-8")
                    self.assertIsNone(ARTICLE.search(text), f"{reference.name} 不得出现条文编号")

    def test_reference_links_exist(self) -> None:
        pattern = re.compile(r"`?(references/[\w./-]+)`?")
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                section = self._section(body_of(path), "参考资料")
                self.assertIsNotNone(section, "缺少 参考资料 节")
                for match in pattern.finditer(section):
                    target = path.parent / match.group(1)
                    self.assertTrue(target.is_file(), f"缺少引用文件 {match.group(1)}")

    def test_no_verbatim_duplication(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                body_blocks = paragraphs(body_of(path))
                reference_blocks: set[str] = set()
                for reference in (path.parent / "references").glob("*.md"):
                    reference_blocks |= paragraphs(reference.read_text(encoding="utf-8"))
                self.assertEqual(sorted(body_blocks & reference_blocks), [], "正文与 references 存在逐字重复段落")

    def test_skill_declares_constraint_grading(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                section = self._section(body_of(path), "核心规则") or ""
                self.assertIn("硬约束", section, "核心规则 缺少硬约束说明")
                self.assertIn("软偏好", section, "核心规则 缺少软偏好说明")

    def test_skill_core_rules_have_example_and_uncertainty(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                core = self._section(body_of(path), "核心规则") or ""
                h3 = H3.findall(core)
                self.assertIn("示例", h3, "核心规则 缺少 ### 示例")
                self.assertIn("不确定性处理", h3, "核心规则 缺少 ### 不确定性处理")
                self.assertLess(h3.index("示例"), h3.index("验收"), "示例 须在 验收 之前")
                self.assertLess(h3.index("不确定性处理"), h3.index("验收"), "不确定性处理 须在 验收 之前")
                example = self._h3_text(core, "示例")
                self.assertIn("好", example, "示例 缺少正例")
                self.assertIn("差", example, "示例 缺少反例")

    @staticmethod
    def _section(body: str, title: str) -> str | None:
        match = re.search(rf"^## {re.escape(title)}\s*$(.*?)(?=^## |\Z)", body, re.M | re.S)
        return match.group(1) if match else None

    @staticmethod
    def _h3_text(body: str, title: str) -> str:
        match = re.search(rf"^### {re.escape(title)}\s*$(.*?)(?=^### |^## |\Z)", body, re.M | re.S)
        return match.group(1) if match else ""


if __name__ == "__main__":
    unittest.main()
