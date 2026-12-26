#!/usr/bin/env python3
"""Markdown format validation entry point: the implementation lives in the markdown_lint package; this file keeps the compatibility exports.

Usage: python3 check.py [--strict] <target file>
Exit codes: 0 no errors; 1 errors present; 2 argument, dependency, or file problem.
"""

from markdown_lint.checks import check_anchors, check_format
from markdown_lint.cli import main, parse_args
from markdown_lint.constants import ERROR, SUGGESTION, WARNING
from markdown_lint.loader import load_markdown_it
from markdown_lint.model import Doc, Finding
from markdown_lint.paths import resolve_reference, safe_exists
from markdown_lint.text import (
    collapse_label,
    count_inline_backticks,
    count_marker,
    count_row_cells,
    github_slug,
    split_row_cells,
    strip_inline_code,
)

__all__ = [
    "Doc",
    "ERROR",
    "Finding",
    "SUGGESTION",
    "WARNING",
    "check_anchors",
    "check_format",
    "collapse_label",
    "count_inline_backticks",
    "count_marker",
    "count_row_cells",
    "github_slug",
    "load_markdown_it",
    "main",
    "parse_args",
    "resolve_reference",
    "safe_exists",
    "split_row_cells",
    "strip_inline_code",
]

if __name__ == "__main__":
    raise SystemExit(main())
