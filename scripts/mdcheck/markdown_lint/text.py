"""Line-level text utilities: quote prefixes, inline code, cells, and marker counting."""


def strip_quote_prefix(line: str) -> str:
    """Strip the `>` prefix from blockquote lines, for comparing fences and tables against source text."""
    current = line
    while True:
        stripped = current.lstrip()
        if not stripped.startswith(">"):
            return current
        current = stripped[1:]
        if current.startswith(" "):
            current = current[1:]


def mask_inline_code(line: str) -> str:
    """Replace inline code with same-length placeholder characters, for emphasis boundary detection."""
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
    """Replace inline code with same-length whitespace, preserving column positions."""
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
    """Split a table row per GFM rules: only unescaped pipes are separators, and a trailing pipe does not count as a cell."""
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
    """Count the cells of a line per GFM rules: only unescaped pipes count as separators."""
    return max(len(split_row_cells(line)), 1)


def count_inline_backticks(line: str) -> int:
    """Count the unescaped backticks in a line."""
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
    """Count the emphasis markers in a line that are unescaped and not swallowed by a longer marker."""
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
    """Convert heading text to an anchor per GitHub rules."""
    lowered = text.strip().lower()
    kept: list[str] = []
    for ch in lowered:
        if ch.isalnum() or ch in "-_":
            kept.append(ch)
        elif ch.isspace():
            kept.append(" ")
    return "".join(kept).replace(" ", "-")
