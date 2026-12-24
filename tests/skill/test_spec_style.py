#!/usr/bin/env python3
"""规范文档体例契约：定位、验收节位置、无编号与 references 覆盖。

用标准库 unittest 编写：
    python3 -B -m unittest discover -s tests/skill -p 'test_*.py'
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SKILLS = sorted((REPO / "skills").glob("*/SKILL.md"))
REFERENCES = sorted((REPO / "skills").glob("*/references/*.md"))
SPEC_DOCS = (
    REPO / "rules" / "global-agent-behavior-constraints.md",
    REPO / "AGENTS.md",
    REPO / "CONTRIBUTING.md",
    REPO / "GOVERNANCE.md",
    REPO / "SECURITY.md",
    REPO / "docs" / "hooks-and-injection.md",
    REPO / "docs" / "prompt-style.md",
    REPO / "docs" / "release.md",
    REPO / "docs" / "threat-model.md",
    REPO / "shared" / "commands" / "constraints-check.md",
)
ARTICLE = re.compile(r"第 [A-Z]{2,5}-\d+ 条")
CLAUSE = re.compile(r"^[一二三四五六七八九十]+、", re.M)
ITEM = re.compile(r"^（[一二三四五六七八九十]+）", re.M)
H1 = re.compile(r"^# (.+)$", re.M)
H2 = re.compile(r"^## (.+)$", re.M)
H3 = re.compile(r"^### (.+)$", re.M)
REFERENCE = re.compile(r"`(references/[\w./-]+)`")


def body_of(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return text[end + 5:]
    return text


def section(text: str, title: str) -> str | None:
    match = re.search(rf"^## {re.escape(title)}\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    return match.group(1) if match else None


def first_paragraph(text: str) -> str:
    lines = text.splitlines()
    index = 0
    while index < len(lines) and not lines[index].strip():
        index += 1
    if index < len(lines) and lines[index].startswith("# "):
        index += 1
    while index < len(lines) and not lines[index].strip():
        index += 1
    block: list[str] = []
    while index < len(lines) and lines[index].strip():
        block.append(lines[index].strip())
        index += 1
    return " ".join(block)


class SpecStyleTest(unittest.TestCase):
    def test_spec_docs_have_positioning(self) -> None:
        for path in SPEC_DOCS:
            with self.subTest(doc=path.relative_to(REPO)):
                self.assertTrue(H1.search(body_of(path)), f"{path} 缺少 H1")
                self.assertTrue(
                    first_paragraph(body_of(path)).startswith("**定位**："),
                    f"{path} 首段必须以 **定位**： 开头",
                )

    def test_positioning_names_audience(self) -> None:
        for path in SKILLS + REFERENCES:
            with self.subTest(doc=path.relative_to(REPO)):
                self.assertIn(
                    "面向", first_paragraph(body_of(path)),
                    f"{path} 定位缺少读者或适用角色",
                )

    def test_references_have_positioning(self) -> None:
        for path in REFERENCES:
            with self.subTest(reference=path.relative_to(REPO)):
                self.assertTrue(H1.search(body_of(path)), f"{path} 缺少 H1")
                self.assertTrue(
                    first_paragraph(body_of(path)).startswith("**定位**："),
                    f"{path} 首段必须以 **定位**： 开头",
                )

    def test_acceptance_section_is_last(self) -> None:
        for path in (SPEC_DOCS + tuple(REFERENCES)):
            with self.subTest(doc=path.relative_to(REPO)):
                titles = H2.findall(body_of(path))
                self.assertIn("验收", titles, f"{path} 缺少 ## 验收")
                self.assertEqual(titles.count("验收"), 1, f"{path} 只能有一个 ## 验收")
                self.assertEqual(titles[-1], "验收", f"{path} 的 ## 验收 必须是最后一个 H2")
                body = section(body_of(path), "验收") or ""
                self.assertTrue(
                    re.search(r"^- \S", body, re.M), f"{path} 的验收节不得为空"
                )
        for path in SKILLS:
            with self.subTest(skill=path.parent.name):
                core = section(body_of(path), "核心规则") or ""
                h3 = H3.findall(core)
                self.assertIn("验收", h3, f"{path} 缺少 ### 验收")
                self.assertEqual(h3.count("验收"), 1, f"{path} 只能有一个 ### 验收")
                self.assertEqual(h3[-1], "验收", f"{path} 的 ### 验收 必须是核心规则最后一个 H3")

    def test_skill_lists_all_references(self) -> None:
        for path in SKILLS:
            listed = set(REFERENCE.findall(section(body_of(path), "参考资料") or ""))
            actual = {
                f"references/{item.name}"
                for item in sorted((path.parent / "references").glob("*.md"))
            }
            with self.subTest(skill=path.parent.name):
                self.assertEqual(sorted(actual - listed), [], f"{path} 未列出全部 references")

    def test_no_article_numbering(self) -> None:
        for path in (SPEC_DOCS + tuple(REFERENCES) + tuple(SKILLS)):
            text = body_of(path)
            with self.subTest(doc=path.relative_to(REPO)):
                self.assertIsNone(ARTICLE.search(text), f"{path} 不得出现条文编号")
                self.assertIsNone(CLAUSE.search(text), f"{path} 不得出现款编号")
                self.assertIsNone(ITEM.search(text), f"{path} 不得出现项编号")


if __name__ == "__main__":
    unittest.main()
