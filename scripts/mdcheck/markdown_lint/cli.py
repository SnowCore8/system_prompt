"""Command-line entry: argument parsing, output, and exit codes."""

from __future__ import annotations

import sys
from pathlib import Path

from markdown_lint.checks import check_anchors, check_format
from markdown_lint.constants import ERROR, SUGGESTION, WARNING
from markdown_lint.loader import load_markdown_it
from markdown_lint.model import Doc

USAGE = "Usage: python3 check.py [--strict] <target file>"


def parse_args(argv: list[str]) -> tuple[str, bool]:
    positional: list[str] = []
    strict = False
    for arg in argv:
        if arg in ("-h", "--help"):
            print(USAGE)
            raise SystemExit(0)
        if arg == "--strict":
            strict = True
        elif arg.startswith("--"):
            print(f"Unknown argument: {arg}", file=sys.stderr)
            raise SystemExit(2)
        else:
            positional.append(arg)
    if len(positional) != 1:
        print(USAGE, file=sys.stderr)
        raise SystemExit(2)
    return positional[0], strict


def main() -> int:
    target, strict = parse_args(sys.argv[1:])
    path = Path(target)
    if not path.is_file():
        print(f"File does not exist: {path}", file=sys.stderr)
        return 2

    md = load_markdown_it()
    if md is None:
        return 2

    try:
        text = path.read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        print(f"Read failed: {path}: {exc}", file=sys.stderr)
        return 2

    doc = Doc(text, md)
    findings = check_format(doc, path.resolve().parent) + check_anchors(doc)
    order = {ERROR: 0, WARNING: 1, SUGGESTION: 2}
    findings.sort(key=lambda f: (order[f.level], f.line or 0))

    longest = max(
        ((len(line), i) for i, line in doc.content_lines), default=(0, 0)
    )
    print(
        f"File {path} | Lines {len(doc.content_lines)}"
        f" (excluding blank lines, code blocks, HTML blocks, and front matter; blank lines {doc.blank_count})"
        f" | Headings {len(doc.headings)} | Fences {len(doc.fences)}"
        f" | Tables {len(doc.tables)} | Links {len(doc.links)}"
    )
    print(f"Longest line {longest[0]} chars ({'L' + str(longest[1]) if longest[1] else 'none'})")
    print()

    for level in (ERROR, WARNING, SUGGESTION):
        items = [finding for finding in findings if finding.level == level]
        print(f"[{level}] {len(items)}")
        for finding in items:
            where = f"L{finding.line}" if finding.line else "whole file"
            print(f"  - {where}  {finding.rule}  {finding.message}")
            print(f"      Reason: {finding.reason}")
            print(f"      Fix: {finding.fix}")
        print()

    errors = sum(1 for finding in findings if finding.level == ERROR)
    warnings = sum(1 for finding in findings if finding.level == WARNING)
    failed = errors + warnings > 0 if strict else errors > 0
    print(
        "Result:",
        "fail" if failed else "pass",
        "(strict mode: warnings also count as failure)" if strict else "",
    )
    return 1 if failed else 0
