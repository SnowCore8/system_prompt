#!/usr/bin/env python3
"""skill 结构契约：解剖、维度索引、去重与编码约束边界。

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
REQUIRED_SECTIONS = ("触发信号", "管辖范围", "边界排除", "效力层级", "编码约束", "维度索引", "参考资料")
MAX_DESCRIPTION_BYTES = 1024
HINT = re.compile(r"\[[^\]]+\]")
INDEX_HEADER = "| 编号 | 维度名 | 首条规则 | 详情 |"
NUMBERED_HEADING = re.compile(r"^## (\d+)\.\s+(.+)$", re.M)
DELETED_SKILLS = ("project-lifecycle", "planning", "collaboration", "operations")
MANAGEMENT_TOKEN = re.compile(r"\b(?:S[0-7]|G[0-7]|R[0-2])\b")
MANAGEMENT_HEADINGS = ("## 生命周期定位", "## 门禁与证据")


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


def paragraphs(text: str) -> set[str]:
    blocks = re.split(r"\n\s*\n", text)
    return {block.strip() for block in blocks if len(block.strip()) > 80}


class SkillsMetaTest(unittest.TestCase):
    def test_name_matches_directory(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                self.assertEqual(frontmatter_of(path).get("name"), path.parent.name)

    def test_argument_hint_uses_brackets(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                hint = frontmatter_of(path).get("argument-hint", "")
                self.assertTrue(hint, "缺少 argument-hint")
                self.assertRegex(hint, HINT)

    def test_description_states_mandatory_trigger(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                description = frontmatter_of(path).get("description", "")
                self.assertIn("必须加载本 skill", description, "description 缺少必须加载的触发条件")
                self.assertNotIn("时加载", description, "description 应使用必须加载，不使用时加载")
                for term in ("管辖", "不适用于", "生命周期", "门禁", "阶段", "风险级别", "角色", "工件", "度量"):
                    self.assertNotIn(term, description, f"description 不得含{term}")
                self.assertNotRegex(description, r"覆盖[^。；]+；", "description 不得写覆盖范围")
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

    def test_required_sections_in_order(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                titles = tuple(H2.findall(body_of(path)))
                self.assertEqual(titles, REQUIRED_SECTIONS, "二级标题序列不符合编码约束契约")

    def test_no_management_sections(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                body = body_of(path)
                for heading in MANAGEMENT_HEADINGS:
                    self.assertNotIn(heading, body, f"仍含管理节 {heading}")

    def test_dimension_index(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                body = body_of(path)
                section = self._section(body, "维度索引")
                self.assertIsNotNone(section, "缺少 维度索引 节")
                self.assertIn(INDEX_HEADER, section, "维度索引表头不符")
                rows = re.findall(r"^\|\s*(\d+)\s*\|([^|]*)\|([^|]*)\|([^|]*)\|", section, re.M)
                self.assertTrue(rows, "维度索引没有可解析的行")
                numbers = [int(row[0]) for row in rows]
                self.assertEqual(numbers, list(range(1, len(rows) + 1)), "维度编号不连续")
                for number, name, rule, detail in rows:
                    self.assertTrue(rule.strip().endswith("。"), "首条规则列应是一句规则")
                    match = re.fullmatch(r"\s*`?references/([\w./-]+)`?\s+第\s+(\d+)\s+节\s*", detail.strip())
                    self.assertTrue(match, f"详情列格式不符: {detail}")
                    reference = path.parent / "references" / match.group(1)
                    self.assertTrue(reference.is_file(), f"缺少 {match.group(1)}")
                    headings = NUMBERED_HEADING.findall(reference.read_text(encoding="utf-8"))
                    self.assertGreaterEqual(
                        len(headings), int(match.group(2)),
                        f"{match.group(1)} 的编号节不足",
                    )
                    titles = {int(index): title.strip() for index, title in headings}
                    self.assertEqual(
                        titles.get(int(match.group(2))), name.strip(),
                        f"维度名与 {match.group(1)} 第 {match.group(2)} 节标题不一致",
                    )

    def test_no_prefix_self_reference(self) -> None:
        pattern = re.compile(r"`[a-z0-9-]+/references/[^`]+`")
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                self.assertIsNone(pattern.search(body_of(path)), "references 应使用同目录相对名")

    def test_no_verbatim_duplication(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                body_blocks = paragraphs(body_of(path))
                reference_blocks: set[str] = set()
                for reference in (path.parent / "references").glob("*.md"):
                    reference_blocks |= paragraphs(reference.read_text(encoding="utf-8"))
                self.assertEqual(sorted(body_blocks & reference_blocks), [], "正文与 references 存在逐字重复段落")

    def test_no_cross_reference_duplication(self) -> None:
        corpus: dict[Path, set[str]] = {}
        for path in skill_files():
            blocks = paragraphs(body_of(path))
            for reference in (path.parent / "references").glob("*.md"):
                blocks |= paragraphs(reference.read_text(encoding="utf-8"))
            corpus[path.parent] = blocks
        seen: dict[str, Path] = {}
        for skill, blocks in corpus.items():
            for block in blocks:
                owner = seen.get(block)
                if owner is not None and owner != skill:
                    self.fail(f"{owner.name} 与 {skill.name} 存在逐字重复段落: {block[:60]}...")
                seen.setdefault(block, skill)

    def test_no_deleted_skill_references(self) -> None:
        for path in skill_files():
            corpus = "\n".join(
                p.read_text(encoding="utf-8") for p in (path.parent / "references").glob("*.md")
            ) + body_of(path)
            for name in DELETED_SKILLS:
                with self.subTest(skill=path.parent.name, deleted=name):
                    self.assertNotIn(f"`{name}`", corpus, "仍引用已删除的管理 skill")

    def test_no_management_tokens(self) -> None:
        for path in skill_files():
            corpus = "\n".join(
                p.read_text(encoding="utf-8") for p in (path.parent / "references").glob("*.md")
            ) + body_of(path)
            with self.subTest(skill=path.parent.name):
                self.assertIsNone(MANAGEMENT_TOKEN.search(corpus), "仍含阶段/门禁/风险级别编号")

    def test_lifecycle_reference_absent(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                self.assertFalse((path.parent / "references" / "lifecycle.md").exists(), "仍保留生命周期引用文件")

    @staticmethod
    def _section(body: str, title: str) -> str | None:
        match = re.search(rf"^## {re.escape(title)}\s*$(.*?)(?=^## |\Z)", body, re.M | re.S)
        return match.group(1) if match else None


if __name__ == "__main__":
    unittest.main()
