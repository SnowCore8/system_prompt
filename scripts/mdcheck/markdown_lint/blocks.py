"""块级结构规则检测：空行、块间距、标题、引用、围栏、强调与分隔线。"""

from __future__ import annotations

import re

from markdown_lint.constants import BLOCK_START_RE
from markdown_lint.model import Doc, Heading
from markdown_lint.text import (
    mask_inline_code,
    split_row_cells,
    strip_quote_prefix,
)

BLOCK_BEFORE_LABELS = {
    "heading_open": "标题",
    "fence": "代码块",
    "blockquote_open": "引用块",
    "bullet_list_open": "列表",
    "ordered_list_open": "列表",
    "table_open": "表格",
}

BLOCK_AFTER_LABELS = {
    "fence": "代码块",
    "bullet_list_open": "列表",
    "ordered_list_open": "列表",
    "table_open": "表格",
    "blockquote_open": "引用块",
}


def find_long_blank_runs(doc: Doc, limit: int = 2) -> list[int]:
    """连续多个空行；代码块与 HTML 块里的空行不算。"""
    out: list[int] = []
    run = 0
    skip = doc.code_lines | doc.html_lines
    for i, line in enumerate(doc.raw, 1):
        if i in skip or line.strip():
            run = 0
            continue
        run += 1
        if run == limit:
            out.append(i - limit + 1)
    return out


def find_blocks_without_blank_before(doc: Doc) -> list[tuple[int, str]]:
    """找顶层块前缺少空行的情况。"""
    out: list[tuple[int, str]] = []
    skip = doc.front_matter | doc.code_lines | doc.html_lines
    for token in doc.tokens:
        label = BLOCK_BEFORE_LABELS.get(token.type)
        if not label or token.level != 0 or not token.map:
            continue
        start = token.map[0] + 1
        if start <= 1:
            continue
        previous = start - 1
        if previous in skip:
            continue
        previous_text = strip_quote_prefix(doc.raw[previous - 1]).strip()
        if not previous_text:
            continue
        if re.match(r"^#{1,6}\s", previous_text):
            continue
        out.append((start, label))
    return out


def find_blocks_without_blank_after(doc: Doc) -> list[tuple[int, str]]:
    """找顶层块后直接接正文的情况。"""
    out: list[tuple[int, str]] = []
    skip = doc.front_matter | doc.code_lines | doc.html_lines
    for token in doc.tokens:
        label = BLOCK_AFTER_LABELS.get(token.type)
        if not label or token.level != 0 or not token.map:
            continue
        next_index = token.map[1]
        while next_index > token.map[0] and not doc.raw[next_index - 1].strip():
            next_index -= 1
        if next_index >= len(doc.raw):
            continue
        next_line_no = next_index + 1
        if next_line_no in skip:
            continue
        text = strip_quote_prefix(doc.raw[next_index]).strip()
        if not text or BLOCK_START_RE.match(text):
            continue
        out.append((next_line_no, label))
    return out


def find_headings_with_extra_space(doc: Doc) -> list[int]:
    """找 `#` 后用了多个空格的标题。"""
    out: list[int] = []
    skip = doc.code_lines | doc.html_lines
    for i, line in enumerate(doc.raw, 1):
        if i in skip:
            continue
        text = strip_quote_prefix(line)
        if re.match(r"^#{1,6} {2,}\S", text):
            out.append(i)
    return out


def find_indented_headings(doc: Doc) -> list[int]:
    """找顶层标题前的 1–3 空格缩进。"""
    out: list[int] = []
    for token in doc.tokens:
        if token.type != "heading_open" or token.level != 0 or not token.map:
            continue
        line = token.map[0] + 1
        if re.match(r"^ {1,3}#{1,6}\s", doc.raw[line - 1]):
            out.append(line)
    return out


def find_quote_marker_space(doc: Doc) -> list[int]:
    """找 `>` 后没有空格的引用行。"""
    out: list[int] = []
    skip = doc.code_lines | doc.html_lines
    for i, line in enumerate(doc.raw, 1):
        if i in skip:
            continue
        text = line.lstrip(" ")
        if len(line) - len(text) > 3:
            continue
        if re.match(r"^>(?=[^\s>])", text):
            out.append(i)
    return out


def find_fence_style_mismatch(doc: Doc) -> list[tuple[int, str]]:
    """找同一文件里混用的反引号与波浪号围栏。"""
    marks: dict[str, int] = {}
    for token in doc.tokens:
        if token.type != "fence" or not token.map:
            continue
        mark = (token.markup or "`")[0]
        marks.setdefault(mark, token.map[0] + 1)
    if len(marks) <= 1:
        return []
    first = next(iter(marks))
    return [(line, mark) for mark, line in marks.items() if mark != first]


def find_emphasis_style_mismatch(doc: Doc) -> list[tuple[int, str, str]]:
    """找同一文件里混用的斜体或粗体标记。"""
    groups: dict[str, dict[str, int]] = {"斜体": {}, "粗体": {}}
    for token in doc.tokens:
        if token.type != "inline" or not token.map:
            continue
        line = token.map[0] + 1
        for child in token.children or []:
            if child.type == "em_open" and child.markup:
                groups["斜体"].setdefault(child.markup, line)
            elif child.type == "strong_open" and child.markup:
                groups["粗体"].setdefault(child.markup, line)
    out: list[tuple[int, str, str]] = []
    for label, marks in groups.items():
        if len(marks) <= 1:
            continue
        first = next(iter(marks))
        for mark, line in marks.items():
            if mark != first:
                out.append((line, label, mark))
    return out


def find_hr_style_mismatch(doc: Doc) -> list[tuple[int, str]]:
    """找同一文件里混用的分隔线样式。"""
    marks: dict[str, int] = {}
    for token in doc.tokens:
        if token.type != "hr" or not token.map:
            continue
        if token.map[0] + 1 in doc.front_matter:
            continue
        mark = (token.markup or "---").strip()
        marks.setdefault(mark, token.map[0] + 1)
    if len(marks) <= 1:
        return []
    first = next(iter(marks))
    return [(line, mark) for mark, line in marks.items() if mark != first]


def find_emphasis_spacing(doc: Doc) -> list[tuple[int, str]]:
    """找强调标记内侧留空白的行，这种写法不会渲染成强调。"""
    out: list[tuple[int, str]] = []
    skip = doc.code_lines | doc.html_lines
    for i, line in enumerate(doc.raw, 1):
        if i in skip:
            continue
        text = mask_inline_code(line)
        for marker in ("**", "__", "~~"):
            positions: list[int] = []
            index = 0
            while True:
                index = text.find(marker, index)
                if index < 0:
                    break
                if index > 0 and text[index - 1] == chr(92):
                    index += len(marker)
                    continue
                positions.append(index)
                index += len(marker)
            for pair in range(0, len(positions) - 1, 2):
                opening, closing = positions[pair], positions[pair + 1]
                after = opening + len(marker)
                if after < len(text) and text[after] in (" ", chr(9)):
                    out.append((i, marker))
                    break
                if closing > 0 and text[closing - 1] in (" ", chr(9)):
                    out.append((i, marker))
                    break
    return out


def find_setext_headings(doc: Doc) -> list[Heading]:
    """找下划线式（setext）标题。"""
    return [heading for heading in doc.headings if heading.markup in ("=", "-")]


def find_atx_closing_hashes(doc: Doc) -> list[tuple[int, str]]:
    """找 ATX 标题末尾的收尾井号。"""
    out: list[tuple[int, str]] = []
    for heading in doc.headings:
        if not 0 < heading.line <= len(doc.raw):
            continue
        line = doc.raw[heading.line - 1].strip()
        if not line.startswith("#"):
            continue
        core = line.rstrip("#")
        if core != line and core.endswith(" "):
            out.append((heading.line, line))
    return out


def find_multiple_h1(doc: Doc) -> list[Heading]:
    """找除第一个之外的一级标题；引用块里的标题不算文档标题。"""
    out: list[Heading] = []
    seen = False
    for heading in doc.headings:
        if heading.level != 1 or heading.depth != 0:
            continue
        if seen:
            out.append(heading)
        seen = True
    return out


def find_indented_code_blocks(doc: Doc) -> list[int]:
    """找缩进式代码块的起始行。"""
    return list(doc.indented_code)


def find_fence_info_issues(doc: Doc) -> list[tuple[int, str]]:
    """找信息串含多个标记的代码围栏。"""
    return [
        (start, info)
        for start, _end, info in doc.fences
        if len(info.split()) > 1
    ]


def _ordered_item(line: str) -> tuple[int, int, str] | None:
    """解析行首的有序列表标记，返回（缩进、编号、分隔符）。"""
    stripped = line.lstrip(" ")
    indent = len(line) - len(stripped)
    digits = 0
    while digits < len(stripped) and digits < 9 and stripped[digits].isdigit():
        digits += 1
    if digits == 0 or digits >= len(stripped) or stripped[digits] not in ".)":
        return None
    if digits + 1 >= len(stripped) or stripped[digits + 1] != " ":
        return None
    return indent, int(stripped[:digits]), stripped[digits]


def find_ordered_list_mismatch(doc: Doc) -> list[tuple[int, int, int]]:
    """找编号跳跃或重复的有序列表项；全用 1 的写法不报。"""
    out: list[tuple[int, int, int]] = []
    skip = doc.code_lines | doc.html_lines
    last: dict[int, tuple[int, str]] = {}
    for i, line in enumerate(doc.raw, 1):
        if i in skip:
            continue
        item = _ordered_item(line)
        if item is None:
            if line.strip():
                indent = len(line) - len(line.lstrip(" "))
                for key in [key for key in last if indent <= key]:
                    del last[key]
            continue
        indent, number, marker = item
        previous = last.get(indent)
        if previous is not None and previous[1] == marker:
            if number != previous[0] + 1 and number != 1:
                out.append((i, previous[0], number))
        last[indent] = (number, marker)
    return out


def find_list_marker_extra_space(doc: Doc) -> list[int]:
    """找列表标记后用了两个及以上空格的行。"""
    out: list[int] = []
    skip = doc.code_lines | doc.html_lines
    for i, line in enumerate(doc.raw, 1):
        if i in skip:
            continue
        stripped = line.lstrip(" ")
        if len(line) - len(stripped) > 3:
            continue
        marker_len = 0
        if stripped[:1] in ("-", "*", "+"):
            marker_len = 1
        else:
            digits = 0
            while digits < len(stripped) and stripped[digits].isdigit():
                digits += 1
            if digits == 0 or digits >= len(stripped) or stripped[digits] not in ".)":
                continue
            marker_len = digits + 1
        rest = stripped[marker_len:]
        spaces = len(rest) - len(rest.lstrip(" "))
        if spaces >= 2 and len(rest) > spaces:
            out.append(i)
    return out


def find_task_checkbox_case(doc: Doc) -> list[int]:
    """找使用大写 X 的任务列表勾选标记。"""
    out: list[int] = []
    skip = doc.code_lines | doc.html_lines
    for i, line in enumerate(doc.raw, 1):
        if i in skip:
            continue
        stripped = line.lstrip(" ")
        if len(line) - len(stripped) > 3:
            continue
        rest = ""
        if stripped[:1] in ("-", "*", "+"):
            rest = stripped[1:]
        else:
            item = _ordered_item(line)
            if item is None:
                continue
            digits = 0
            while digits < len(stripped) and stripped[digits].isdigit():
                digits += 1
            rest = stripped[digits + 1:]
        if not rest.startswith(" "):
            continue
        if rest.lstrip(" ").startswith("[X]"):
            out.append(i)
    return out


def find_table_empty_header(doc: Doc) -> list[int]:
    """找表头含空单元格的表格。"""
    out: list[int] = []
    for table in doc.tables:
        if not 0 < table.start <= len(doc.raw):
            continue
        cells = split_row_cells(doc.raw[table.start - 1])
        if any(not cell.strip() for cell in cells):
            out.append(table.start)
    return out


def find_leading_blank(doc: Doc) -> int | None:
    """找文件开头的空行。"""
    if doc.text.strip() and doc.raw and not doc.raw[0].strip():
        return 1
    return None


INVISIBLE_CHARS = (
    (chr(0x00A0), "不换行空格"),
    (chr(0x200B), "零宽空格"),
    (chr(0x00AD), "软连字符"),
    (chr(0x2060), "词连接符"),
)


def find_invisible_chars(doc: Doc) -> list[tuple[int, list[str]]]:
    """找正文里肉眼不可见的字符；代码块与 HTML 块不查。"""
    out: list[tuple[int, list[str]]] = []
    skip = doc.code_lines | doc.html_lines
    for i, line in enumerate(doc.raw, 1):
        if i in skip:
            continue
        names = [label for char, label in INVISIBLE_CHARS if char in line]
        if names:
            out.append((i, names))
    return out
