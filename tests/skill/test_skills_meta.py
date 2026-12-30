#!/usr/bin/env python3
"""Qoder 技能与 Agent Skills 契约检查。

检查名称与描述约束、四段正文结构、SKILL.md 行数限制与一级相对资源链接。
只使用标准库 unittest：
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
    "## 输入要求",
    "## 执行步骤",
    "## 输出格式",
    "## 边界与错误处理",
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
                self.assertTrue(1 <= len(name) <= MAX_NAME, "名称长度必须为 1–64 字符")
                self.assertRegex(name, NAME, "名称只允许小写字母、数字与连字符")

    def test_frontmatter_only_name_and_description(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                meta, _ = parse(path)
                self.assertEqual(set(meta), {"name", "description"}, "frontmatter 只能包含 name 与 description")

    def test_description_present_and_bounded(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                meta, _ = parse(path)
                description = meta.get("description", "")
                self.assertTrue(description, "description 不能为空")
                self.assertGreaterEqual(len(description), MIN_DESCRIPTION, "description 少于 50 字符")
                self.assertLessEqual(len(description), MAX_DESCRIPTION, "description 超过 300 字符")
                self.assertRegex(description, r"不用于|Not used for|Not for", "description 缺少排除边界")

    def test_required_sections_in_order(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                _, body = parse(path)
                headings = [line for line in body.splitlines() if line.startswith("## ")]
                self.assertEqual(
                    headings[: len(REQUIRED_SECTIONS)],
                    list(REQUIRED_SECTIONS),
                    "SKILL.md 必须按输入要求、执行步骤、输出格式、边界与错误处理组织",
                )

    def test_descriptions_are_distinct(self) -> None:
        descriptions = [parse(path)[0].get("description", "") for path in skill_files()]
        self.assertEqual(len(descriptions), len(set(descriptions)), "description 必须互不相同")

    def test_body_within_line_limit(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                _, body = parse(path)
                self.assertTrue(body.strip(), "SKILL.md 正文不能为空")
                self.assertLessEqual(len(body.splitlines()), MAX_SKILL_LINES, "SKILL.md 超过 500 行")

    def test_reference_links_are_one_level_and_exist(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                _, body = parse(path)
                for target in LINK.findall(body):
                    self.assertRegex(
                        target,
                        r"^(?:references/[^/]+\.md|scripts/[^/]+|assets/[^/]+)$",
                        "技能资源必须使用一级相对路径",
                    )
                    self.assertTrue((path.parent / target).is_file(), f"引用的文件不存在：{target}")

    def test_all_reference_files_are_linked(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                _, body = parse(path)
                linked = set(LINK.findall(body))
                actual = {
                    f"references/{item.name}"
                    for item in sorted((path.parent / "references").glob("*.md"))
                }
                self.assertEqual(sorted(actual - linked), [], "存在未被 SKILL.md 链接的引用文件")


if __name__ == "__main__":
    unittest.main()
