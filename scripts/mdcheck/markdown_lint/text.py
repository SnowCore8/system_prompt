"""行级文本工具：引用前缀、行内代码、单元格与标记计数。"""


def strip_quote_prefix(line: str) -> str:
    """去掉引用块的 `>` 前缀，用于按源文本比对围栏与表格。"""
    current = line
    while True:
        stripped = current.lstrip()
        if not stripped.startswith(">"):
            return current
        current = stripped[1:]
        if current.startswith(" "):
            current = current[1:]


def mask_inline_code(line: str) -> str:
    """把行内代码替换为等长占位字符，用于强调边界判断。"""
    out: list[str] = []
    fence = False
    for ch in line:
        if ch == "`":
            fence = not fence
            out.append("x")
        elif fence:
            out.append("x")
        else:
            out.append(ch)
    return "".join(out)


def strip_inline_code(line: str) -> str:
    """把行内代码替换成等长空白，保留列位置。"""
    out: list[str] = []
    fence = False
    for ch in line:
        if ch == "`":
            fence = not fence
            out.append(" ")
        elif fence:
            out.append(" ")
        else:
            out.append(ch)
    return "".join(out)


def split_row_cells(line: str) -> list[str]:
    """按 GFM 规则拆表格行：只有未转义的管道才是分隔符，行尾管道不算单元格。"""
    text = strip_quote_prefix(line).strip()
    if text.startswith("|"):
        text = text[1:]
    cells: list[str] = []
    current: list[str] = []
    i = 0
    last_pipe = False
    while i < len(text):
        if text[i] == chr(92) and i + 1 < len(text):
            current.append(text[i])
            current.append(text[i + 1])
            last_pipe = False
            i += 2
            continue
        if text[i] == "|":
            cells.append("".join(current))
            current = []
            last_pipe = True
        else:
            current.append(text[i])
            last_pipe = False
        i += 1
    if not last_pipe:
        cells.append("".join(current))
    return cells or [""]


def count_row_cells(line: str) -> int:
    """按 GFM 规则数一行的单元格数：只有未转义的管道才算分隔符。"""
    return max(len(split_row_cells(line)), 1)


def count_inline_backticks(line: str) -> int:
    """数一行里未转义的反引号个数。"""
    count = 0
    i = 0
    while i < len(line):
        if line[i] == "\\" and i + 1 < len(line):
            i += 2
            continue
        if line[i] == "`":
            count += 1
        i += 1
    return count


def count_marker(line: str, marker: str) -> int:
    """数一行里未转义、未被更长标记吞掉的强调标记个数。"""
    count = 0
    i = 0
    while i < len(line):
        if line[i] == "\\" and i + 1 < len(line):
            i += 2
            continue
        if line.startswith(marker, i):
            count += 1
            while line.startswith(marker, i):
                i += len(marker)
            continue
        i += 1
    return count


def collapse_label(label: str) -> str:
    return " ".join(label.split()).casefold()


def github_slug(text: str) -> str:
    """按 GitHub 规则把标题文字转成锚点。"""
    lowered = text.strip().lower()
    kept: list[str] = []
    for ch in lowered:
        if ch.isalnum() or ch in "-_":
            kept.append(ch)
        elif ch.isspace():
            kept.append(" ")
    return "".join(kept).replace(" ", "-")
