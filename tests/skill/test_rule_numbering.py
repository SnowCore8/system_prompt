#!/usr/bin/env python3
"""条文编号与引用契约。

编号规则：第X条（稳定 ID）短标题；ID 扁平、唯一；同一前缀在文件内从 1 连续编号；
款用一、二、…；项用（一）（二）…；跨条引用只指向已定义的稳定 ID。
"""

from __future__ import annotations

import re
import unittest
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
REFERENCES = sorted((REPO / "skills").glob("*/references/*.md"))
FILES = [REPO / "rules" / "global-user-constraints.md"] + sorted((REPO / "skills").glob("*/SKILL.md")) + REFERENCES
ALL = FILES
HEAD = re.compile(r"^(#{3,4}) 第 ([A-Z]+)-(\d+) 条（(.+)）$", re.M)
CLAUSE = re.compile(r"^([一二三四五六七八九十]+)、", re.M)
ITEM = re.compile(r"^（([一二三四五六七八九十]+)）", re.M)
ID_TOKEN = re.compile(r"`([A-Z]{2,5}-\d+)`")
ID_REF = re.compile(r"第 ([A-Z]{2,5}-\d+) 条")
ID_ANY = re.compile(r"(?<![\w-])([A-Z]{2,5}-\d+)(?![\w-])")
EXTERNAL_PREFIXES = {"UTF", "SHA", "TLS", "CVE", "HTTP", "HTTPS", "ISO", "RFC", "SPDX", "OWASP", "CWE", "PEP", "ECMA", "IEEE", "IANA", "JSON", "YAML", "URL", "DNS", "TCP", "UDP", "AES", "RSA", "HMAC", "JWT"}
NUMERALS = "一二三四五六七八九十"


class RuleNumberingTest(unittest.TestCase):
    def test_headings_are_flat_and_numbered_continuously(self) -> None:
        for path in FILES:
            text = path.read_text(encoding="utf-8")
            by_prefix: dict[str, list[int]] = defaultdict(list)
            for match in HEAD.finditer(text):
                _level, prefix, number, title = match.groups()
                self.assertTrue(title.strip(), f"{path}: {prefix}-{number} 缺少标题")
                by_prefix[prefix].append(int(number))
            for prefix, numbers in by_prefix.items():
                self.assertEqual(numbers, list(range(1, len(numbers) + 1)), f"{path}: {prefix} 编号不连续")

    def test_ids_are_unique(self) -> None:
        seen: dict[str, Path] = {}
        for path in FILES:
            for rid in re.findall(r"^#{3,4} 第 ([A-Z]+-\d+) 条", path.read_text(encoding="utf-8"), re.M):
                self.assertNotIn(rid, seen, f"{rid} 同时出现在 {seen.get(rid)} 与 {path}")
                seen[rid] = path

    def test_clause_and_item_numbering(self) -> None:
        for path in FILES:
            text = path.read_text(encoding="utf-8")
            matches = list(HEAD.finditer(text))
            for index, match in enumerate(matches):
                end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
                body = text[match.end():end]
                clauses = CLAUSE.findall(body)
                self.assertTrue(clauses, f"{path}: {match.group(2)} 缺少款")
                self.assertEqual(clauses, list(NUMERALS[:len(clauses)]), f"{path}: {match.group(2)} 款号不连续")
                parts = re.split(r"^[一二三四五六七八九十]+、", body, flags=re.M)[1:]
                for part_index, part in enumerate(parts, 1):
                    items = ITEM.findall(part)
                    if items:
                        self.assertEqual(
                            items, list(NUMERALS[:len(items)]),
                            f"{path}: {match.group(2)} 第 {part_index} 款项号不连续",
                        )

    def test_cross_references_exist(self) -> None:
        defined = set()
        for path in FILES:
            defined |= set(re.findall(r"^#{3,4} 第 ([A-Z]+-\d+) 条", path.read_text(encoding="utf-8"), re.M))
        for path in ALL:
            text = path.read_text(encoding="utf-8")
            for rid in set(ID_TOKEN.findall(text) + ID_REF.findall(text) + ID_ANY.findall(text)):
                prefix = rid.split("-")[0]
                if prefix in EXTERNAL_PREFIXES:
                    continue
                self.assertIn(rid, defined, f"{path}: 引用未定义的规则 {rid}")


if __name__ == "__main__":
    unittest.main()
