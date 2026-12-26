"""CommonMark parser loading."""

import sys

from markdown_lint.constants import DEPENDENCY


def load_markdown_it():
    """Load the CommonMark parser; print the install command and return None when the dependency is missing."""
    try:
        from markdown_it import MarkdownIt
    except ImportError:
        print(f"Missing dependency; install it first: python3 -m pip install '{DEPENDENCY}'", file=sys.stderr)
        return None
    return MarkdownIt("commonmark", {"html": True}).enable("table").enable("strikethrough")
