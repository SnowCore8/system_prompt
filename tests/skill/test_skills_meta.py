#!/usr/bin/env python3
"""skill 结构契约：解剖、维度索引、去重与当前事实表述。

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
REQUIRED_SECTIONS = ("适用范围与优先级", "生命周期定位", "门禁与证据", "维度索引", "参考资料")
ALLOWED_SECTION_SEQUENCES = (
    REQUIRED_SECTIONS,
    ("适用范围与优先级", "生命周期定位", "门禁与证据", "核心规则", "维度索引", "参考资料"),
)
MAX_LINES = 250
MAX_DESCRIPTION_BYTES = 1024
HINT = re.compile(r"\[[^\]]+\]")
INDEX_HEADER = "| 编号 | 维度名 | 首条规则 | 详情 |"
NUMBERED_HEADING = re.compile(r"^## (\d+)\.\s+(.+)$", re.M)
HISTORY_TERMS = ("来源清单", "取证日期", "版本基线", "历史沿革", "新旧对照", "迁移说明")
INVENTORY = REPO / "docs" / "prompt-inventory.md"
INVENTORY_ROW = re.compile(r"^\| `([a-z0-9-]+)` \| [^|]+ \| ([^|]*) \|$", re.M)
POINTER = re.compile(r"`([a-z][a-z0-9-]+)`")
MAPPINGS = REPO / "skills" / "project-lifecycle" / "references" / "mappings.md"
CONTENT_MAP = REPO / "docs" / "content-map.md"
CHARTER = REPO / "rules" / "global-user-constraints.md"
STAGE_RANGE = re.compile(r"S([0-7])\s*[–-]\s*S([0-7])")
STAGE_TOKEN = re.compile(r"S([0-7])")
GATE_TOKEN = re.compile(r"G([0-7])")
SKILL_TOKEN = re.compile(r"`([a-z0-9-]+)`")
DECISION = re.compile(r"\b(Hold|Recycle|No-Go|Go|Conditional Go)\b")
GATE_ROW = re.compile(r"^\| (G[0-7][^|]*) \| ([^|]*) \| ([^|]*) \|$", re.M)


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


def inventory_rows() -> dict[str, str]:
    return {name: exclusion for name, exclusion in INVENTORY_ROW.findall(INVENTORY.read_text(encoding="utf-8"))}


def stage_set(cell: str) -> set[int]:
    stages = {int(value) for value in STAGE_TOKEN.findall(STAGE_RANGE.sub("", cell))}
    for low, high in STAGE_RANGE.findall(cell):
        stages |= set(range(int(low), int(high) + 1))
    return stages


def mapping_rows() -> dict[str, tuple[str, str]]:
    text = MAPPINGS.read_text(encoding="utf-8")
    section = text.split("## 1. skill 归属", 1)[1].split("## 2.", 1)[0]
    rows = re.findall(r"^\| `([a-z0-9-]+)` \| ([^|]+) \| ([^|]+) \| [^|]+ \|$", section, re.M)
    return {name: (stages, gates) for name, stages, gates in rows}


def content_map_rows() -> dict[str, tuple[str, str]]:
    rows = re.findall(
        r"^\| `([a-z0-9-]+)` \| ([^|]+) \| ([^|]+) \| [^|]+ \|$",
        CONTENT_MAP.read_text(encoding="utf-8"),
        re.M,
    )
    return {name: (stages, gates) for name, stages, gates in rows}


def stage_coverage() -> dict[int, set[str]]:
    text = MAPPINGS.read_text(encoding="utf-8")
    section = text.split("## 2. 阶段覆盖（第 1 节倒排）", 1)[1].split("## 3.", 1)[0]
    coverage: dict[int, set[str]] = {}
    current: int | None = None
    for line in section.splitlines():
        bullet = re.match(r"^- S([0-7])[^：]*：(.*)$", line)
        if bullet:
            current = int(bullet.group(1))
            coverage[current] = set(SKILL_TOKEN.findall(bullet.group(2)))
        elif current is not None and line.startswith("  "):
            coverage[current] |= set(SKILL_TOKEN.findall(line))
        elif line.strip():
            current = None
    return coverage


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

    def test_description_states_scope_and_exclusion(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                description = frontmatter_of(path).get("description", "")
                self.assertIn("适用于", description)
                self.assertIn("不适用于", description)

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
                titles = H2.findall(body_of(path))
                self.assertTrue(titles, "缺少二级标题")
                self.assertEqual(titles[0], REQUIRED_SECTIONS[0])
                self.assertEqual(titles[-1], REQUIRED_SECTIONS[-1])
                found = [title for title in titles if title in REQUIRED_SECTIONS]
                self.assertEqual(found, list(REQUIRED_SECTIONS), "必要节缺失或顺序错误")

    def test_section_sequence_whitelist(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                titles = tuple(H2.findall(body_of(path)))
                self.assertIn(titles, ALLOWED_SECTION_SEQUENCES, f"二级标题序列不在白名单: {titles}")

    def test_lifecycle_reference_present(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                self.assertTrue(
                    (path.parent / "references" / "lifecycle.md").is_file(),
                    "缺少 references/lifecycle.md",
                )

    def test_body_length(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                self.assertLessEqual(len(body_of(path).splitlines()), MAX_LINES)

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
                body = body_of(path)
                self.assertIsNone(pattern.search(body), "references 应使用同目录相对名")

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

    def test_no_history_wording(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                texts = [body_of(path)]
                texts += [reference.read_text(encoding="utf-8") for reference in (path.parent / "references").glob("*.md")]
                for term in HISTORY_TERMS:
                    for text in texts:
                        self.assertNotIn(term, text, f"出现历史性措辞: {term}")

    def test_inventory_exclusions_match_descriptions(self) -> None:
        rows = inventory_rows()
        self.assertEqual(
            sorted(rows),
            sorted(path.parent.name for path in skill_files()),
            "台账行与 skill 目录不一致",
        )
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                description = frontmatter_of(path).get("description", "")
                exclusion = description.split("不适用于", 1)[1] if "不适用于" in description else ""
                self.assertEqual(
                    sorted(POINTER.findall(exclusion)),
                    sorted(POINTER.findall(rows[path.parent.name])),
                    "排除指针与 description 不同步",
                )

    def test_mappings_stage_coverage_is_inversion(self) -> None:
        rows = mapping_rows()
        self.assertEqual(
            sorted(rows),
            sorted(path.parent.name for path in skill_files()),
            "mappings 第 1 节行与 skill 目录不一致",
        )
        expected = {
            stage: {name for name, (stages, _gates) in rows.items() if stage in stage_set(stages)}
            for stage in range(8)
        }
        self.assertEqual(stage_coverage(), expected, "mappings 第 2 节不是第 1 节的倒排")

    def test_content_map_mirrors_mappings(self) -> None:
        mappings = mapping_rows()
        mirror = content_map_rows()
        self.assertEqual(sorted(mirror), sorted(mappings), "content-map 的 skill 行与 mappings 不一致")
        for name, (stages, gates) in mappings.items():
            with self.subTest(skill=name):
                mirrored_stages, mirrored_gates = mirror[name]
                self.assertEqual(stage_set(mirrored_stages), stage_set(stages), "主责阶段与 mappings 不一致")
                self.assertEqual(
                    sorted(GATE_TOKEN.findall(mirrored_gates)),
                    sorted(GATE_TOKEN.findall(gates)),
                    "门禁与 mappings 不一致",
                )

    def test_charter_stage_entries_covered_by_mappings(self) -> None:
        charter = CHARTER.read_text(encoding="utf-8")
        section = charter.split("### 2.6", 1)[1].split("### 2.7", 1)[0]
        rows = mapping_rows()
        entries = re.findall(r"^\| (S[0-7](?:/S[0-7])*)[^|]*\| ([^|]+) \|", section, re.M)
        self.assertTrue(entries, "未解析到章程 2.6 的 skill 索引表")
        for stages, skills in entries:
            for stage in re.findall(r"S([0-7])", stages):
                for name in SKILL_TOKEN.findall(skills):
                    with self.subTest(skill=name, stage=stage):
                        self.assertIn(
                            int(stage), stage_set(rows[name][0]),
                            f"章程 {stages} 行列出 {name}，但其主责阶段不含 S{stage}",
                        )

    def test_gate_failure_actions_name_decisions(self) -> None:
        for path in skill_files():
            with self.subTest(skill=path.parent.name):
                section = self._section(body_of(path), "门禁与证据")
                self.assertIsNotNone(section, "缺少 门禁与证据 节")
                rows = GATE_ROW.findall(section)
                self.assertTrue(rows, "门禁证据表没有可解析的行")
                for gate, _evidence, action in rows:
                    self.assertRegex(action, DECISION, f"{gate.strip()} 的失败动作未写明门禁决定")

    @staticmethod
    def _section(body: str, title: str) -> str | None:
        match = re.search(rf"^## {re.escape(title)}\s*$(.*?)(?=^## |\Z)", body, re.M | re.S)
        return match.group(1) if match else None


if __name__ == "__main__":
    unittest.main()
