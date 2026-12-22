#!/usr/bin/env python3
"""全量 spec 体例契约：定位、验收节、情态要求与无编号。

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
    REPO / "README.md",
    REPO / "GLOSSARY.md",
    REPO / "docs" / "content-map.md",
    REPO / "docs" / "hooks-and-injection.md",
    REPO / "docs" / "prompt-inventory.md",
    REPO / "docs" / "prompt-style.md",
    REPO / "docs" / "release.md",
    REPO / "docs" / "threat-model.md",
    REPO / "npm" / "qoder" / "README.md",
    REPO / "plugins" / "qoder" / "README.md",
    REPO / "plugins" / "dsh" / "README.md",
    REPO / "shared" / "commands" / "constraints-check.md",
)
MODAL = re.compile(r"必须|不得|应当|可以|禁止|严禁|须|仅当")
ARTICLE = re.compile(r"第 [A-Z]{2,5}-\d+ 条")
CLAUSE = re.compile(r"^[一二三四五六七八九十]+、", re.M)
ITEM = re.compile(r"^（[一二三四五六七八九十]+）", re.M)
FENCE = re.compile(r"^(```|~~~)")
H1 = re.compile(r"^# (.+)$", re.M)
H2 = re.compile(r"^## (.+)$", re.M)
H3 = re.compile(r"^### (.+)$", re.M)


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


def list_items(text: str) -> list[str]:
    items: list[str] = []
    fenced = False
    for line in text.splitlines():
        if FENCE.match(line.strip()):
            fenced = not fenced
            continue
        if fenced:
            continue
        stripped = line.strip()
        if stripped.startswith("- [ ]"):
            continue
        if stripped.startswith("- "):
            items.append(stripped[2:].strip())
    return items


class SpecStyleTest(unittest.TestCase):
    def test_non_skill_docs_have_positioning(self) -> None:
        for path in (SPEC_DOCS):
            with self.subTest(doc=path.relative_to(REPO)):
                self.assertTrue(H1.search(body_of(path)), f"{path} 缺少 H1")
                self.assertTrue(
                    first_paragraph(body_of(path)).startswith("**定位**："),
                    f"{path} 首段必须以 **定位**： 开头",
                )

    def test_references_have_positioning(self) -> None:
        for path in REFERENCES:
            with self.subTest(reference=path.relative_to(REPO)):
                self.assertTrue(H1.search(body_of(path)), f"{path} 缺少 H1")
                self.assertTrue(
                    first_paragraph(body_of(path)).startswith("**定位**："),
                    f"{path} 首段必须以 **定位**： 开头",
                )

    def test_each_doc_has_single_acceptance_section(self) -> None:
        for path in (SPEC_DOCS + tuple(REFERENCES)):
            with self.subTest(doc=path.relative_to(REPO)):
                titles = H2.findall(body_of(path))
                self.assertEqual(
                    titles.count("验收"), 1, f"{path} 必须有且只有一个 ## 验收"
                )
        for path in SKILLS:
            with self.subTest(skill=path.parent.name):
                core = section(body_of(path), "核心规则") or ""
                self.assertEqual(
                    H3.findall(core).count("验收"),
                    1,
                    f"{path} 核心规则末尾必须有且只有一个 ### 验收",
                )

    def test_skill_core_rules_use_modal(self) -> None:
        for path in SKILLS:
            core = section(body_of(path), "核心规则") or ""
            core = re.sub(r"^### 验收\s*$.*\Z", "", core, flags=re.M | re.S)
            for item in list_items(core):
                with self.subTest(skill=path.parent.name, item=item[:40]):
                    self.assertRegex(item, MODAL, f"{path} 核心规则条目缺少情态动词: {item}")

    def test_references_use_modal(self) -> None:
        for path in REFERENCES:
            for item in list_items(body_of(path)):
                with self.subTest(reference=path.relative_to(REPO), item=item[:40]):
                    self.assertRegex(item, MODAL, f"{path} 条目缺少情态动词: {item}")

    def test_spec_docs_use_modal(self) -> None:
        for path in SPEC_DOCS:
            text = body_of(path)
            terms = section(text, "术语")
            if terms is not None:
                text = text.replace(terms, "")
            for item in list_items(text):
                with self.subTest(doc=path.relative_to(REPO), item=item[:40]):
                    self.assertRegex(item, MODAL, f"{path} 条目缺少情态动词: {item}")

    def test_no_article_numbering(self) -> None:
        for path in (SPEC_DOCS + tuple(REFERENCES) + tuple(SKILLS)):
            text = body_of(path)
            with self.subTest(doc=path.relative_to(REPO)):
                self.assertIsNone(ARTICLE.search(text), "不得出现条文编号")
                self.assertIsNone(CLAUSE.search(text), "不得出现款编号")
                self.assertIsNone(ITEM.search(text), "不得出现项编号")


if __name__ == "__main__":
    unittest.main()
