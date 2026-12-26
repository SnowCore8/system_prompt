"""Markdown format validator: validates format only; does not judge whether content follows writing rules."""

from markdown_lint.checks import check_anchors, check_format
from markdown_lint.model import Doc, Finding

__all__ = ["Doc", "Finding", "check_anchors", "check_format"]
