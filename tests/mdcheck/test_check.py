#!/usr/bin/env python3
"""Self-test cases for check.py.

Written with the standard-library unittest:
    python3 -B -m unittest discover -s tests/mdcheck -p 'test_*.py'
"""

from __future__ import annotations

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts" / "mdcheck"))

import check  # noqa: E402

MD = check.load_markdown_it()
BASE = Path("/nonexistent-base")


def build(text: str) -> check.Doc:
    return check.Doc(text, MD)


def all_findings(text: str, base: Path = BASE) -> list[check.Finding]:
    return check.check_format(build(text), base)


def rules_of(text: str, base: Path = BASE) -> list[str]:
    return [finding.rule for finding in all_findings(text, base)]


def run_main(*args: str) -> tuple[int, str, str]:
    old_argv = sys.argv
    out, err = io.StringIO(), io.StringIO()
    sys.argv = ["check.py", *args]
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = check.main()
    finally:
        sys.argv = old_argv
    return code, out.getvalue(), err.getvalue()


class DocParsingTest(unittest.TestCase):
    """Basic parsing of the Markdown structure."""

    def test_setext_headings(self):
        text = "Role and Objective\n==================\n\nOutput Format\n-------------\n\n- Result.\n"
        doc = build(text)
        self.assertEqual(
            [(h.level, h.text) for h in doc.headings],
            [(1, "Role and Objective"), (2, "Output Format")],
        )

    def test_atx_and_setext_mixed(self):
        text = "Role and Objective\n==================\n\n## Subsection\n\nBody text.\n"
        self.assertEqual([h.level for h in build(text).headings], [1, 2])

    def test_rich_heading_text(self):
        doc = build("# **Role** and [Target](https://example.invalid)\n\nBody text.\n")
        self.assertEqual(doc.headings[0].text, "Role and Target")

    def test_inline_code_in_heading(self):
        doc = build("# Test with `pytest`\n\nBody text.\n")
        self.assertEqual(doc.headings[0].text, "Test with pytest")

    def test_bom_stripped(self):
        doc = build("\ufeff# Title\n\nBody text.\n")
        self.assertEqual([h.level for h in doc.headings], [1])

    def test_front_matter_skipped(self):
        text = "---\nname: demo\ndescription: Description\n---\n\n# Title\n\nBody text.\n"
        doc = build(text)
        self.assertEqual(doc.front_matter, {1, 2, 3, 4})
        self.assertEqual([h.text for h in doc.headings], ["Title"])

    def test_blank_line_inside_delimiters_not_front_matter(self):
        text = "---\nname: demo\n\n# Title\n---\n\nBody text.\n"
        self.assertEqual(build(text).front_matter, set())

    def test_thematic_breaks_not_front_matter(self):
        text = "---\n\n# Title\n\n---\n\nBody text\n"
        self.assertEqual(build(text).front_matter, set())

    def test_quote_fence_closed(self):
        text = "> ```text\n> Fence inside quote\n> ```\n"
        self.assertIsNone(build(text).unclosed)

    def test_indented_code_lines(self):
        text = "# Title\n\nBody text.\n\n    code\n    more\n"
        self.assertEqual(build(text).code_lines, {5, 6})

    def test_table_cells(self):
        text = "| Alpha | Beta |\n|---|---|\n| 1 | 2 | 3 |\n"
        self.assertEqual([(t.start, t.cols) for t in build(text).tables], [(1, [2, 3])])

    def test_html_block_lines(self):
        text = "# Title\n\n<div>\nBody text\n</div>\n"
        self.assertEqual(build(text).html_lines, {3, 4, 5})

    def test_content_lines_and_blank_count(self):
        text = "# Title\n\n```\ncode\n```\n\nBody text.\n"
        doc = build(text)
        self.assertEqual(doc.blank_count, 2)
        self.assertEqual([line for _, line in doc.content_lines], ["# Title", "Body text."])


class HeadingTest(unittest.TestCase):
    def test_missing_space_reported(self):
        self.assertIn("MD-HEAD-SPACE", rules_of("# Title\n\n##NoSpace\n"))

    def test_closing_hashes_not_reported(self):
        self.assertNotIn("MD-HEAD-SPACE", rules_of("# Title\n\n## Subsection ##\n"))

    def test_heading_space_in_fence_ignored(self):
        self.assertNotIn("MD-HEAD-SPACE", rules_of("# Title\n\n```\n##NoSpace\n```\n"))

    def test_first_heading_not_h1(self):
        self.assertIn("MD-HEAD-START", rules_of("## Title\n\nBody text.\n"))

    def test_first_heading_h1(self):
        self.assertNotIn("MD-HEAD-START", rules_of("# Title\n\n## Subsection\n"))

    def test_level_jump(self):
        self.assertIn("MD-HEAD-JUMP", rules_of("# Title\n\n### Subsection\n"))

    def test_normal_levels(self):
        self.assertNotIn("MD-HEAD-JUMP", rules_of("# Title\n\n## Subsection\n\n### Grandchild section\n"))

    def test_empty_heading(self):
        self.assertIn("MD-HEAD-EMPTY", rules_of("# Title\n\n##\n\nBody text.\n"))

    def test_duplicate_heading_case_insensitive(self):
        text = "# Title\n\n## Example\n\nAlpha.\n\n## example\n\nBeta.\n"
        self.assertIn("MD-HEAD-DUP", rules_of(text))

    def test_distinct_headings(self):
        self.assertNotIn("MD-HEAD-DUP", rules_of("# Title\n\n## Alpha\n\n## Beta\n"))


class ListTest(unittest.TestCase):
    def test_missing_space_cjk(self):
        # The fixture is CJK on purpose: the flag-like exclusion `^--?[A-Za-z]`
        # in the list-marker check does not cover CJK, so this line is reported.
        self.assertIn("MD-LIST-SPACE", rules_of("# Title\n\n-项内容。\n"))

    def test_missing_space_latin(self):
        self.assertIn("MD-LIST-SPACE", rules_of("# Title\n\n1.Item content.\n"))

    def test_glob_flag_negative_not_reported(self):
        for line in ("- Only change *.py files.", "- Use the --flag argument.", "- Temperature -5 degrees."):
            with self.subTest(line=line):
                self.assertNotIn("MD-LIST-SPACE", rules_of(f"# Title\n\n{line}\n"))

    def test_thematic_break_not_reported(self):
        self.assertNotIn(
            "MD-LIST-SPACE", rules_of("# Title\n\n- Previous item.\n\n---\n\n- Next item.\n")
        )

    def test_bold_paragraph_at_line_start_is_not_a_list(self):
        self.assertNotIn("MD-LIST-SPACE", rules_of("# Title\n\n**Key conclusion**: Body text.\n"))

    def test_mixed_marker_same_run(self):
        self.assertIn("MD-LIST-MARKER", rules_of("# Title\n\n- a\n* b\n"))

    def test_marker_change_between_runs_allowed(self):
        self.assertNotIn("MD-LIST-MARKER", rules_of("# Title\n\n- a\n\n* b\n"))

    def test_nested_mixed_marker(self):
        self.assertIn("MD-LIST-MARKER", rules_of("# Title\n\n- a\n  - b\n  * c\n"))

    def test_ordered_list_not_starting_at_one(self):
        self.assertIn("MD-LIST-START", rules_of("# Title\n\n5. a\n6. b\n"))

    def test_ordered_list_from_one(self):
        self.assertNotIn("MD-LIST-START", rules_of("# Title\n\n1. a\n2. b\n"))

    def test_empty_list_item(self):
        self.assertIn("MD-LIST-EMPTY", rules_of("# Title\n\n- \n- b\n"))

    def test_sibling_indent_mismatch(self):
        self.assertIn("MD-LIST-INDENT", rules_of("# Title\n\n- a\n    - a1\n  - a2\n"))

    def test_too_deep_loses_structure(self):
        self.assertIn("MD-LIST-INDENT", rules_of("# Title\n\n- a\n      - b\n"))

    def test_valid_indents(self):
        text = "# Title\n\n- a\n  - b\n\n- c\n   - d\n\n- e\n    - f\n"
        self.assertNotIn("MD-LIST-INDENT", rules_of(text))

    def test_separate_lists_do_not_conflict(self):
        self.assertNotIn("MD-LIST-INDENT", rules_of("# Title\n\n- a\n  - b\n\n- c\n    - d\n"))

    def test_ordered_deep_indent_ok(self):
        self.assertNotIn("MD-LIST-INDENT", rules_of("# Title\n\n1. a\n      1. b\n"))

    def test_indented_code_exempt(self):
        self.assertNotIn("MD-LIST-INDENT", rules_of("# Title\n\nBody text.\n\n    - Inside code\n"))


class TableTest(unittest.TestCase):
    def test_extra_cell(self):
        text = "# Title\n\n| Alpha | Beta |\n|---|---|\n| 1 | 2 | 3 |\n"
        self.assertIn("MD-TABLE-COLS", rules_of(text))

    def test_escaped_pipe_not_counted(self):
        text = "# Title\n\n| Alpha | Beta |\n|---|---|\n| a \\| b | c |\n"
        self.assertNotIn("MD-TABLE-COLS", rules_of(text))

    def test_unescaped_pipe_in_code_span_is_counted(self):
        text = "# Title\n\n| Alpha | Beta |\n|---|---|\n| `x | y` | 2 |\n"
        self.assertIn("MD-TABLE-COLS", rules_of(text))

    def test_missing_delimiter_row(self):
        self.assertIn("MD-TABLE-BROKEN", rules_of("# Title\n\n|a|b|\n|1|2|\n"))

    def test_short_delimiter_row(self):
        self.assertIn("MD-TABLE-BROKEN", rules_of("# Title\n\n|a|b|\n|-|\n|1|2|\n"))

    def test_valid_table(self):
        self.assertNotIn("MD-TABLE-BROKEN", rules_of("# Title\n\n|a|b|\n|-|-|\n|1|2|\n"))

    def test_single_pipe_line(self):
        self.assertNotIn("MD-TABLE-BROKEN", rules_of("# Title\n\n| Command | Description |\n"))

    def test_pipe_rows_in_fence(self):
        self.assertNotIn("MD-TABLE-BROKEN", rules_of("# Title\n\n```\n|a|b|\n|1|2|\n```\n"))

    def test_broken_table_in_quote(self):
        self.assertIn("MD-TABLE-BROKEN", rules_of("> # Title\n>\n> |a|b|\n> |1|2|\n"))

    def test_valid_table_in_quote(self):
        self.assertNotIn(
            "MD-TABLE-BROKEN", rules_of("> # Title\n>\n> |a|b|\n> |-|-|\n> |1|2|\n")
        )


class LinkTest(unittest.TestCase):
    def test_undefined_reference(self):
        self.assertIn("MD-LINK-REF", rules_of("# Title\n\nSee [Text][undefined].\n"))

    def test_defined_reference(self):
        text = "# Title\n\nSee [Text][docs].\n\n[docs]: https://example.invalid\n"
        self.assertNotIn("MD-LINK-REF", rules_of(text))

    def test_definition_in_fence_not_counted(self):
        text = "# Title\n\nSee [Text][docs].\n\n```\n[docs]: /x.md\n```\n"
        self.assertIn("MD-LINK-REF", rules_of(text))

    def test_duplicate_definition(self):
        text = "# Title\n\nSee [Text][docs].\n\n[docs]: /a.md\n[docs]: /b.md\n"
        self.assertIn("MD-LINK-DEF-DUP", rules_of(text))

    def test_inline_link_not_reference(self):
        self.assertNotIn(
            "MD-LINK-REF", rules_of("# Title\n\nSee [Text](https://example.invalid).\n")
        )

    def test_multiline_definition(self):
        text = "See [Text][doc].\n\n[doc]:\n  https://a.invalid\n"
        self.assertNotIn("MD-LINK-REF", rules_of(text))

    def test_definition_inside_list(self):
        text = "See [Text][doc].\n\n- [doc]: https://a.invalid\n"
        self.assertNotIn("MD-LINK-REF", rules_of(text))

    def test_collapsed_reference_used(self):
        text = "See [doc].\n\n[doc]: https://a.invalid\n"
        self.assertNotIn("MD-LINK-DEF-UNUSED", rules_of(text))

    def test_uppercase_label_matches(self):
        text = "See [Text][DOC].\n\n[doc]: https://a.invalid\n"
        self.assertNotIn("MD-LINK-REF", rules_of(text))

    def test_unused_definition(self):
        self.assertIn("MD-LINK-DEF-UNUSED", rules_of("# Title\n\n[a]: https://a.invalid\n"))

    def test_empty_label(self):
        self.assertIn("MD-LINK-EMPTY", rules_of("# Title\n\nSee [](https://example.invalid).\n"))

    def test_empty_target(self):
        self.assertIn("MD-LINK-EMPTY", rules_of("# Title\n\nSee [Text]().\n"))

    def test_empty_image_alt(self):
        self.assertIn("MD-LINK-EMPTY", rules_of("# Title\n\n![](https://example.invalid/a.png)\n"))

    def test_image_wrapped_link_not_empty(self):
        text = "# Title\n\n[![Image](https://example.invalid/a.png)](https://example.invalid/b)\n"
        self.assertNotIn("MD-LINK-EMPTY", rules_of(text))

    def test_broken_link_syntax(self):
        self.assertIn("MD-LINK-SYNTAX", rules_of("# Title\n\n- Read [Description](a.md then fix.\n"))

    def test_space_in_target(self):
        self.assertIn("MD-LINK-SYNTAX", rules_of("# Title\n\n- Read [Description](my file.md) then fix.\n"))

    def test_valid_link(self):
        self.assertNotIn(
            "MD-LINK-SYNTAX", rules_of("# Title\n\n- Read [Description](https://a.invalid) then fix.\n")
        )

    def test_one_good_one_bad_on_same_line(self):
        text = "# Title\n\n- Read [Good](https://a.invalid) and [Bad](b.md.\n"
        self.assertIn("MD-LINK-SYNTAX", rules_of(text))

    def test_link_syntax_in_fence_ignored(self):
        text = "# Title\n\n```\n- Read [Description](a.md then fix.\n```\n"
        self.assertNotIn("MD-LINK-SYNTAX", rules_of(text))

    def test_valid_link_on_second_line_of_paragraph(self):
        text = "# Title\n\nFirst line.\nSecond line [Description](https://a.invalid).\n"
        self.assertNotIn("MD-LINK-SYNTAX", rules_of(text))

    def test_broken_link_on_second_line_of_paragraph(self):
        text = "# Title\n\nFirst line.\nSecond line [Description](a.md then fix.\n"
        self.assertIn("MD-LINK-SYNTAX", rules_of(text))

    def test_mixed_links_across_paragraph_lines(self):
        text = "# Title\n\nFirst line [Good](https://a.invalid).\nSecond line [Bad](b.md.\n"
        self.assertIn("MD-LINK-SYNTAX", rules_of(text))


class LinkTargetTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "docs").mkdir()
        (self.root / "docs" / "real.md").write_text("# x\n", encoding="utf-8")
        (self.root / "docs" / "my file.md").write_text("# x\n", encoding="utf-8")
        (self.root / "img").mkdir()
        (self.root / "img" / "a.png").write_text("x", encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def _rules(self, text: str) -> list[str]:
        return rules_of(text, self.root)

    def test_missing_target(self):
        self.assertIn("MD-LINK-TARGET", self._rules("# Title\n\nSee [Doc](docs/nope.md).\n"))

    def test_existing_target(self):
        self.assertNotIn("MD-LINK-TARGET", self._rules("# Title\n\nSee [Doc](docs/real.md).\n"))

    def test_external_target(self):
        self.assertNotIn(
            "MD-LINK-TARGET", self._rules("# Title\n\n[Doc](https://e.invalid/a.md)\n")
        )

    def test_anchor_target_not_checked_here(self):
        self.assertNotIn("MD-LINK-TARGET", self._rules("# Title\n\n[Jump](#title)\n"))

    def test_missing_image_target(self):
        self.assertIn("MD-LINK-TARGET", self._rules("# Title\n\n![Image](img/nope.png)\n"))

    def test_existing_image_target(self):
        self.assertNotIn("MD-LINK-TARGET", self._rules("# Title\n\n![Image](img/a.png)\n"))

    def test_percent_encoded_target(self):
        self.assertNotIn(
            "MD-LINK-TARGET", self._rules("# Title\n\n[Doc](docs/my file.md)\n")
        )

    def test_very_long_target_does_not_crash(self):
        self.assertIn("MD-LINK-TARGET", self._rules("# Title\n\n[x](" + "a" * 5000 + ")\n"))

    def test_safe_exists_swallows_oserror(self):
        self.assertFalse(check.safe_exists(self.root / ("a" * 5000)))

    def test_resolve_reference_absolute_missing(self):
        self.assertFalse(check.resolve_reference("/definitely/not/here.md", self.root))

    def test_resolve_reference_empty(self):
        self.assertTrue(check.resolve_reference("", self.root))

    def test_relative_reference_does_not_climb_parents(self):
        (self.root / "SKILL.md").write_text("# skill\n", encoding="utf-8")
        (self.root / "references").mkdir()
        self.assertFalse(check.resolve_reference("SKILL.md", self.root / "references"))

    def test_absolute_existing_reference_rejected(self):
        self.assertFalse(check.resolve_reference(str(self.root / "docs" / "real.md"), self.root))

    def test_parent_relative_reference_resolves(self):
        (self.root / "CHANGELOG.md").write_text("# log\n", encoding="utf-8")
        self.assertTrue(check.resolve_reference("../CHANGELOG.md", self.root / "docs"))


class AnchorTest(unittest.TestCase):
    def _anchors(self, text: str) -> list[str]:
        return [f.rule for f in check.check_anchors(build(text))]

    def test_valid_cjk_anchor(self):
        self.assertNotIn("MD-ANCHOR", self._anchors("# Output format\n\nSee [Format](#output-format).\n"))

    def test_wrong_cjk_anchor(self):
        self.assertIn("MD-ANCHOR", self._anchors("# Output format\n\nSee [Format](#output-spec).\n"))

    def test_english_slug(self):
        self.assertNotIn(
            "MD-ANCHOR", self._anchors("## Role and Objective\n\nSee [Role](#role-and-objective).\n")
        )

    def test_explicit_html_id(self):
        text = '<a id="custom"></a>\n\n# Title\n\nSee [Jump](#custom).\n'
        self.assertNotIn("MD-ANCHOR", self._anchors(text))

    def test_duplicate_heading_suffix(self):
        text = "# Alpha\n\n# Alpha\n\nSee [Second](#alpha-1).\n"
        self.assertNotIn("MD-ANCHOR", self._anchors(text))

    def test_external_and_top_skipped(self):
        text = "# Title\n\nSee [External](https://e.invalid) and [Top](#top).\n"
        self.assertNotIn("MD-ANCHOR", self._anchors(text))

    def test_anchor_in_fence_ignored(self):
        text = "# Title\n\n```\n[Jump](#missing)\n```\n"
        self.assertNotIn("MD-ANCHOR", self._anchors(text))


class InlineTest(unittest.TestCase):
    def test_unbalanced_backtick(self):
        self.assertIn("MD-INLINE-CODE", rules_of("# Title\n\nSee the `pytest usage.\n"))

    def test_balanced_backticks(self):
        self.assertNotIn("MD-INLINE-CODE", rules_of("# Title\n\nSee the `pytest` usage.\n"))

    def test_escaped_backtick(self):
        self.assertNotIn("MD-INLINE-CODE", rules_of("# Title\n\nSee the \\` literal usage `x`.\n"))

    def test_backtick_in_fence(self):
        self.assertNotIn("MD-INLINE-CODE", rules_of("# Title\n\n```\nSingle ` backtick\n```\n"))

    def test_multiline_code_span(self):
        doc = build("# Title\n\nFirst line `abc\nSecond line def` end\n")
        self.assertEqual(doc.unclosed_inline, [])

    def test_unclosed_code_span_across_lines_once(self):
        doc = build("# Title\n\nFirst line `abc\nSecond line def end\n")
        self.assertEqual(doc.unclosed_inline, [3])

    def test_unclosed_bold(self):
        self.assertIn("MD-EMPHASIS", rules_of("# Title\n\nThis is **unclosed.\n"))

    def test_closed_bold(self):
        self.assertNotIn("MD-EMPHASIS", rules_of("# Title\n\nThis is **bold** text.\n"))

    def test_identifier_inside_code(self):
        self.assertNotIn(
            "MD-EMPHASIS", rules_of("# Title\n\nCall `__init__` and `_private`.\n")
        )

    def test_escaped_markers(self):
        self.assertNotIn("MD-EMPHASIS", rules_of("# Title\n\nEscape \\*\\* two asterisks.\n"))

    def test_triple_star(self):
        self.assertNotIn("MD-EMPHASIS", rules_of("# Title\n\n***bold italic*** end.\n"))

    def test_multiline_emphasis(self):
        doc = build("# Title\n\nHere there is **bold\nend** text\n")
        self.assertEqual(doc.unclosed_emphasis, [])

    def test_unclosed_emphasis_across_lines_once(self):
        doc = build("# Title\n\nHere there is **bold\nend text\n")
        self.assertEqual(doc.unclosed_emphasis, [(3, "**")])


class InlineHtmlTest(unittest.TestCase):
    def test_unclosed_tag(self):
        self.assertIn("MD-INLINE-HTML", rules_of("# Title\n\n<b>bold\n"))

    def test_closed_tag(self):
        self.assertNotIn("MD-INLINE-HTML", rules_of("# Title\n\n<b>bold</b>\n"))

    def test_void_and_self_closing(self):
        text = "# Title\n\nBreak<br>continue <img src='x' />\n"
        self.assertNotIn("MD-INLINE-HTML", rules_of(text))

    def test_tag_in_fence(self):
        self.assertNotIn("MD-INLINE-HTML", rules_of("# Title\n\n```\n<b>bold\n```\n"))

    def test_autolink_url(self):
        self.assertNotIn(
            "MD-INLINE-HTML", rules_of("# Title\n\nSee <https://example.invalid> for details.\n")
        )

    def test_autolink_email(self):
        self.assertNotIn(
            "MD-INLINE-HTML", rules_of("# Title\n\nContact <user@example.invalid>.\n")
        )

    def test_placeholders_ignored(self):
        for line in ("Replace <target-file> with a path.", "Return the <T> type.", "See <file>."):
            with self.subTest(line=line):
                self.assertNotIn("MD-INLINE-HTML", rules_of(f"# Title\n\n{line}\n"))

    def test_uppercase_tag_paired(self):
        self.assertNotIn("MD-INLINE-HTML", rules_of("# Title\n\n<DIV>x</div>\n"))

    def test_nested_same_name_unclosed_outer(self):
        self.assertIn("MD-INLINE-HTML", rules_of("# Title\n\n<span><span>text</span>\n"))


class HtmlBlockTest(unittest.TestCase):
    def test_unclosed_block_comment(self):
        text = "# Title\n\n<!-- start\n\n## Swallowed heading\n"
        findings = all_findings(text)
        self.assertIn("MD-HTML-COMMENT", [f.rule for f in findings])
        self.assertEqual(
            next(f.level for f in findings if f.rule == "MD-HTML-COMMENT"), check.ERROR
        )

    def test_closed_block_comment(self):
        self.assertNotIn(
            "MD-HTML-COMMENT", rules_of("# Title\n\n<!-- comment -->\n\nBody text.\n")
        )

    def test_unclosed_inline_comment(self):
        self.assertIn(
            "MD-HTML-COMMENT", rules_of("# Title\n\n- Body text <!-- comment start\n- Next item\n")
        )

    def test_closed_inline_comment(self):
        self.assertNotIn(
            "MD-HTML-COMMENT", rules_of("# Title\n\n- Body text <!-- comment --> end\n")
        )

    def test_unclosed_script(self):
        self.assertIn("MD-HTML-BLOCK", rules_of("<script>\nvar x=1;\n\n# Title\n"))

    def test_unclosed_style(self):
        self.assertIn("MD-HTML-BLOCK", rules_of("<style>\na{}\n\n# Title\n"))

    def test_closed_pre(self):
        self.assertNotIn("MD-HTML-BLOCK", rules_of("<pre>\nText\n</pre>\n\n# Title\n"))

    def test_self_closing_script(self):
        self.assertNotIn("MD-HTML-BLOCK", rules_of('<script src="x" />\n\n# Title\n'))


class FormatTest(unittest.TestCase):
    def test_two_blank_lines(self):
        self.assertIn("MD-BLANK-RUN", rules_of("# Title\n\n\nBody text\n"))

    def test_one_blank_line(self):
        self.assertNotIn("MD-BLANK-RUN", rules_of("# Title\n\nBody text\n"))

    def test_blank_run_reported_once(self):
        found = [f for f in all_findings("# Title\n\n\n\nBody text\n") if f.rule == "MD-BLANK-RUN"]
        self.assertEqual(len(found), 1)

    def test_blank_lines_in_fence_ignored(self):
        self.assertNotIn("MD-BLANK-RUN", rules_of("# Title\n\n```\n\n\n```\n"))

    def test_blank_lines_in_html_ignored(self):
        self.assertNotIn("MD-BLANK-RUN", rules_of("# Title\n\n<pre>\n\n\n</pre>\n"))

    def test_trailing_whitespace(self):
        self.assertIn("MD-TRAILING-WS", rules_of("# Title\n\nBody text. \n"))

    def test_tab(self):
        self.assertIn("MD-TAB", rules_of("# Title\n\nBody text\tcontinues.\n"))

    def test_tab_in_fence_ignored(self):
        self.assertNotIn("MD-TAB", rules_of("# Title\n\n```\n\tx\n```\n"))

    def test_missing_final_newline(self):
        self.assertIn("MD-FINAL-NEWLINE", rules_of("# Title\n\nBody text."))

    def test_present_final_newline(self):
        self.assertNotIn("MD-FINAL-NEWLINE", rules_of("# Title\n\nBody text.\n"))


class FenceTest(unittest.TestCase):
    def test_unclosed_fence_error(self):
        findings = all_findings("# Title\n\n```python\nprint(1)\n")
        self.assertIn("MD-FENCE", [f.rule for f in findings])
        self.assertEqual(next(f.level for f in findings if f.rule == "MD-FENCE"), check.ERROR)

    def test_closed_fence(self):
        self.assertNotIn("MD-FENCE", rules_of("# Title\n\n```python\nprint(1)\n```\n"))


class BomEolTest(unittest.TestCase):
    def test_bom_reported(self):
        self.assertIn("MD-BOM", rules_of("\ufeff# Title\n\nBody text.\n"))

    def test_no_bom_not_reported(self):
        self.assertNotIn("MD-BOM", rules_of("# Title\n\nBody text.\n"))

    def test_mixed_eol_reported(self):
        found = [f for f in all_findings("# Title\r\n\r\nBody text.\n") if f.rule == "MD-EOL"]
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0].line, 3)

    def test_uniform_lf_not_reported(self):
        self.assertNotIn("MD-EOL", rules_of("# Title\n\nBody text.\n"))

    def test_uniform_crlf_not_reported(self):
        self.assertNotIn("MD-EOL", rules_of("# Title\r\n\r\nBody text.\r\n"))


class HeadBlankAfterTest(unittest.TestCase):
    def test_missing_blank_after_reported(self):
        self.assertIn("MD-HEAD-BLANK-AFTER", rules_of("# Title\nBody text.\n"))

    def test_blank_after_not_reported(self):
        self.assertNotIn("MD-HEAD-BLANK-AFTER", rules_of("# Title\n\nBody text.\n"))

    def test_heading_at_end_not_reported(self):
        self.assertNotIn("MD-HEAD-BLANK-AFTER", rules_of("# Title\n"))

    def test_list_after_heading_not_reported(self):
        self.assertNotIn("MD-HEAD-BLANK-AFTER", rules_of("# Title\n- a\n"))

    def test_quote_blank_not_reported(self):
        self.assertNotIn("MD-HEAD-BLANK-AFTER", rules_of("> # Title\n>\n> Body text.\n"))


class FenceLangTest(unittest.TestCase):
    def test_missing_language_reported(self):
        self.assertIn("MD-FENCE-LANG", rules_of("# Title\n\n```\nx\n```\n"))

    def test_language_present_not_reported(self):
        self.assertNotIn("MD-FENCE-LANG", rules_of("# Title\n\n```python\nx\n```\n"))


class EmptyLinkDefinitionTest(unittest.TestCase):
    def test_empty_definition_reported(self):
        self.assertIn("MD-LINK-DEF-EMPTY", rules_of("# Title\n\n[a]:\n"))

    def test_empty_destination_reported(self):
        self.assertIn("MD-LINK-DEF-EMPTY", rules_of("# Title\n\n[a]: <>\n"))

    def test_multiline_definition_ok(self):
        text = "# Title\n\n[a]:\n  https://example.invalid\n"
        self.assertNotIn("MD-LINK-DEF-EMPTY", rules_of(text))

    def test_normal_definition_ok(self):
        text = "# Title\n\n[a]: https://example.invalid\n"
        self.assertNotIn("MD-LINK-DEF-EMPTY", rules_of(text))

    def test_definition_in_fence_ignored(self):
        text = "# Title\n\n```\n[a]:\n```\n"
        self.assertNotIn("MD-LINK-DEF-EMPTY", rules_of(text))


class BlankBeforeBlockTest(unittest.TestCase):
    def test_list_after_heading_not_reported(self):
        self.assertNotIn("MD-BLANK-BEFORE-BLOCK", rules_of("# Title\n- a\n"))

    def test_list_after_paragraph_without_blank(self):
        self.assertIn("MD-BLANK-BEFORE-BLOCK", rules_of("Body text\n- a\n"))

    def test_list_after_heading_with_blank(self):
        self.assertNotIn("MD-BLANK-BEFORE-BLOCK", rules_of("# Title\n\n- a\n"))

    def test_heading_after_paragraph_without_blank(self):
        self.assertIn("MD-BLANK-BEFORE-BLOCK", rules_of("Body text\n# Title\n"))

    def test_fence_after_paragraph_without_blank(self):
        self.assertIn("MD-BLANK-BEFORE-BLOCK", rules_of("Body text\n```python\nx\n```\n"))

    def test_nested_list_not_reported(self):
        self.assertNotIn("MD-BLANK-BEFORE-BLOCK", rules_of("- a\n  - b\n"))

    def test_heading_in_quote_not_reported(self):
        self.assertNotIn("MD-BLANK-BEFORE-BLOCK", rules_of("> # Title\n"))

    def test_table_at_start_not_reported(self):
        self.assertNotIn("MD-BLANK-BEFORE-BLOCK", rules_of("|a|b|\n|-|-|\n|1|2|\n"))


class HeadSpacingTest(unittest.TestCase):
    def test_extra_space_after_hash_reported(self):
        self.assertIn("MD-HEAD-MULTI-SPACE", rules_of("#  Title\n"))

    def test_single_space_after_hash_not_reported(self):
        self.assertNotIn("MD-HEAD-MULTI-SPACE", rules_of("# Title\n"))

    def test_indented_heading_reported(self):
        self.assertIn("MD-HEAD-INDENT", rules_of(" # Title\n"))

    def test_heading_at_column_zero_not_reported(self):
        self.assertNotIn("MD-HEAD-INDENT", rules_of("# Title\n"))

    def test_heading_in_quote_not_indented(self):
        self.assertNotIn("MD-HEAD-INDENT", rules_of("> # Title\n"))


class QuoteSpaceTest(unittest.TestCase):
    def test_missing_space_reported(self):
        self.assertIn("MD-QUOTE-SPACE", rules_of(">Quote\n"))

    def test_space_not_reported(self):
        self.assertNotIn("MD-QUOTE-SPACE", rules_of("> Quote\n"))

    def test_nested_quote_not_reported(self):
        self.assertNotIn("MD-QUOTE-SPACE", rules_of(">> Quote\n"))

    def test_empty_quote_not_reported(self):
        self.assertNotIn("MD-QUOTE-SPACE", rules_of(">\n"))


class BlankAfterBlockTest(unittest.TestCase):
    def test_fence_followed_by_text_reported(self):
        self.assertIn("MD-BLANK-AFTER-BLOCK", rules_of("```python\nx\n```\nBody text\n"))

    def test_fence_followed_by_blank_not_reported(self):
        self.assertNotIn(
            "MD-BLANK-AFTER-BLOCK", rules_of("```python\nx\n```\n\nBody text\n")
        )

    def test_fence_followed_by_heading_not_reported(self):
        self.assertNotIn(
            "MD-BLANK-AFTER-BLOCK", rules_of("```python\nx\n```\n# Title\n")
        )

    def test_list_with_blank_after_not_reported(self):
        self.assertNotIn("MD-BLANK-AFTER-BLOCK", rules_of("- a\n\nBody text\n"))


class FinalBlankTest(unittest.TestCase):
    def test_extra_blank_reported(self):
        self.assertIn("MD-FINAL-BLANK", rules_of("# Title\n\nBody text.\n\n"))

    def test_single_newline_not_reported(self):
        self.assertNotIn("MD-FINAL-BLANK", rules_of("# Title\n\nBody text.\n"))


class LinkTextSpaceTest(unittest.TestCase):
    def test_outer_space_reported(self):
        self.assertIn(
            "MD-LINK-TEXT-SPACE",
            rules_of("[ Text ](https://example.invalid)\n"),
        )

    def test_normal_text_not_reported(self):
        self.assertNotIn(
            "MD-LINK-TEXT-SPACE",
            rules_of("[Text](https://example.invalid)\n"),
        )


class FenceStyleTest(unittest.TestCase):
    def test_mixed_style_reported(self):
        text = "```python\nx\n```\n\n~~~python\ny\n~~~\n"
        self.assertIn("MD-FENCE-STYLE", rules_of(text))

    def test_single_style_not_reported(self):
        text = "```python\nx\n```\n\n```python\ny\n```\n"
        self.assertNotIn("MD-FENCE-STYLE", rules_of(text))


class HrStyleTest(unittest.TestCase):
    def test_mixed_style_reported(self):
        self.assertIn("MD-HR-STYLE", rules_of("---\n\nBody text\n\n***\n"))

    def test_single_style_not_reported(self):
        self.assertNotIn("MD-HR-STYLE", rules_of("---\n\nBody text\n\n---\n"))


class EmphasisStyleTest(unittest.TestCase):
    def test_mixed_em_reported(self):
        self.assertIn("MD-EMPHASIS-STYLE", rules_of("*a* and _b_\n"))

    def test_single_em_not_reported(self):
        self.assertNotIn("MD-EMPHASIS-STYLE", rules_of("*a* and *b*\n"))

    def test_mixed_strong_reported(self):
        self.assertIn("MD-EMPHASIS-STYLE", rules_of("**a** and __b__\n"))

    def test_single_strong_not_reported(self):
        self.assertNotIn("MD-EMPHASIS-STYLE", rules_of("**a** and **b**\n"))


class FormatOnlyTest(unittest.TestCase):
    """Content problems are not judged by the script: this is the boundary of a pure format validation script."""

    def test_content_problems_produce_no_findings(self):
        text = "# Whatever\n\n- Write one sentence.\n"
        self.assertEqual(all_findings(text), [])

    def test_no_content_check_api(self):
        for name in (
            "check_rules",
            "rule_lines",
            "check_duplicates",
            "check_references",
            "check_baseline",
            "check_structure",
        ):
            with self.subTest(name=name):
                self.assertFalse(hasattr(check, name))


class HelperTest(unittest.TestCase):
    def test_strip_inline_code(self):
        line = "Body text: `code` ends."
        stripped = check.strip_inline_code(line)
        self.assertEqual(len(stripped), len(line))
        self.assertNotIn("code", stripped)

    def test_collapse_label(self):
        self.assertEqual(check.collapse_label("  A   B "), "a b")

    def test_github_slug(self):
        self.assertEqual(check.github_slug("Role and Objective"), "role-and-objective")
        self.assertEqual(check.github_slug("Rule S1–S13"), "rule-s1s13")

    def test_count_row_cells(self):
        self.assertEqual(check.count_row_cells("| a | b |"), 2)
        self.assertEqual(check.count_row_cells("| a \\| b | c |"), 2)
        # GFM requires pipes inside code spans to be escaped; when unescaped they count as separators
        self.assertEqual(check.count_row_cells("| `x | y` | 2 |"), 3)

    def test_split_row_cells(self):
        self.assertEqual(check.split_row_cells("| a | b |"), [" a ", " b "])
        self.assertEqual(check.split_row_cells("a | b"), ["a ", " b"])

    def test_count_inline_backticks(self):
        self.assertEqual(check.count_inline_backticks("`a` and \\`"), 2)

    def test_count_marker(self):
        self.assertEqual(check.count_marker("**x**", "**"), 2)
        self.assertEqual(check.count_marker("***x***", "**"), 2)


class CliTest(unittest.TestCase):
    def test_parse_args_strict(self):
        target, strict = check.parse_args(["--strict", "a.md"])
        self.assertEqual(target, "a.md")
        self.assertTrue(strict)

    def test_parse_args_rejects_unknown(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as ctx:
            check.parse_args(["--nope", "a.md"])
        self.assertEqual(ctx.exception.code, 2)

    def test_parse_args_requires_one_target(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as ctx:
            check.parse_args([])
        self.assertEqual(ctx.exception.code, 2)

    def test_help_exits_zero(self):
        with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(SystemExit) as ctx:
            check.parse_args(["--help"])
        self.assertEqual(ctx.exception.code, 0)

    def test_missing_file_returns_2(self):
        with tempfile.TemporaryDirectory() as tmp:
            code, _, err = run_main(str(Path(tmp) / "nope.md"))
        self.assertEqual(code, 2)
        self.assertIn("File does not exist", err)

    def test_clean_file_returns_0(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "doc.md"
            path.write_text("# Title\n\nBody text.\n", encoding="utf-8")
            code, out, _ = run_main(str(path))
        self.assertEqual(code, 0)
        self.assertIn("Result: pass", out)

    def test_mixed_eol_detected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "doc.md"
            path.write_bytes("# Title\r\n\r\nBody text.\n".encode("utf-8"))
            code, out, _ = run_main("--strict", str(path))
        self.assertEqual(code, 1)
        self.assertIn("MD-EOL", out)

    def test_warning_only_returns_0(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "doc.md"
            path.write_text("## Title\n\nBody text.\n", encoding="utf-8")
            code, out, _ = run_main(str(path))
        self.assertEqual(code, 0)
        self.assertIn("MD-HEAD-START", out)

    def test_strict_warning_returns_1(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "doc.md"
            path.write_text("## Title\n\nBody text.\n", encoding="utf-8")
            code, _, _ = run_main("--strict", str(path))
        self.assertEqual(code, 1)

    def test_error_returns_1(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "doc.md"
            path.write_text("# Title\n\n```\nx\n", encoding="utf-8")
            code, out, _ = run_main(str(path))
        self.assertEqual(code, 1)
        self.assertIn("MD-FENCE", out)

    def test_invalid_utf8_returns_2(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "doc.md"
            path.write_bytes(b"\xff\xfe")
            code, _, err = run_main(str(path))
        self.assertEqual(code, 2)
        self.assertIn("Read failed", err)




NL = chr(10)


def text_of(*lines: str) -> str:
    return NL.join(lines) + NL


class SetextHeadingTest(unittest.TestCase):
    def test_setext_style_reported(self):
        text = text_of("Role and Objective", "==================", "", "Body text.")
        self.assertIn("MD-HEAD-SETEXT", rules_of(text))

    def test_atx_not_reported(self):
        self.assertNotIn("MD-HEAD-SETEXT", rules_of(text_of("# Title", "", "Body text.")))

    def test_setext_does_not_trigger_blank_after(self):
        text = text_of("Role and Objective", "==================", "", "Body text.")
        self.assertNotIn("MD-HEAD-BLANK-AFTER", rules_of(text))

    def test_level_is_suggestion(self):
        text = text_of("Role and Objective", "==================", "", "Body text.")
        finding = next(f for f in all_findings(text) if f.rule == "MD-HEAD-SETEXT")
        self.assertEqual(finding.level, check.SUGGESTION)


class ClosingHashTest(unittest.TestCase):
    def test_closing_hashes_reported(self):
        self.assertIn("MD-HEAD-CLOSING", rules_of(text_of("# Title ##", "", "Body text.")))

    def test_plain_heading_not_reported(self):
        self.assertNotIn("MD-HEAD-CLOSING", rules_of(text_of("# Title", "", "Body text.")))

    def test_hash_without_space_not_reported(self):
        self.assertNotIn("MD-HEAD-CLOSING", rules_of(text_of("# Title#", "", "Body text.")))

    def test_fence_ignored(self):
        text = text_of("~~~", "# Title ##", "~~~")
        self.assertNotIn("MD-HEAD-CLOSING", rules_of(text))


class MultipleH1Test(unittest.TestCase):
    def test_two_h1_reported(self):
        self.assertIn("MD-HEAD-MULTI-H1", rules_of(text_of("# Alpha", "", "# Beta")))

    def test_single_h1_not_reported(self):
        self.assertNotIn("MD-HEAD-MULTI-H1", rules_of(text_of("# Alpha", "", "## Beta")))

    def test_quoted_h1_ignored(self):
        self.assertNotIn("MD-HEAD-MULTI-H1", rules_of(text_of("> # Alpha", "", "# Beta")))

    def test_level_is_warning(self):
        finding = next(f for f in all_findings(text_of("# Alpha", "", "# Beta")) if f.rule == "MD-HEAD-MULTI-H1")
        self.assertEqual(finding.level, check.WARNING)


class IndentedCodeTest(unittest.TestCase):
    def test_indented_code_reported(self):
        self.assertIn("MD-CODE-INDENTED", rules_of(text_of("# Title", "", "    code")))

    def test_fenced_code_not_reported(self):
        text = text_of("# Title", "", "~~~python", "code", "~~~")
        self.assertNotIn("MD-CODE-INDENTED", rules_of(text))

    def test_level_is_suggestion(self):
        finding = next(f for f in all_findings(text_of("# Title", "", "    code")) if f.rule == "MD-CODE-INDENTED")
        self.assertEqual(finding.level, check.SUGGESTION)


class OrderedListNumberTest(unittest.TestCase):
    def test_skipped_number_reported(self):
        self.assertIn("MD-LIST-ORDER", rules_of(text_of("# Title", "", "1. a", "3. b")))

    def test_sequential_numbers_ok(self):
        self.assertNotIn("MD-LIST-ORDER", rules_of(text_of("# Title", "", "1. a", "2. b")))

    def test_all_ones_ok(self):
        self.assertNotIn("MD-LIST-ORDER", rules_of(text_of("# Title", "", "1. a", "1. b")))

    def test_continuation_line_keeps_tracking(self):
        text = text_of("# Title", "", "1. a", "   continuation line", "3. b")
        self.assertIn("MD-LIST-ORDER", rules_of(text))

    def test_paragraph_resets_tracking(self):
        text = text_of("# Title", "", "1. a", "", "Body text.", "", "3. b")
        self.assertNotIn("MD-LIST-ORDER", rules_of(text))

    def test_nested_lists_independent(self):
        text = text_of("# Title", "", "1. a", "   1. b", "   2. c", "2. d")
        self.assertNotIn("MD-LIST-ORDER", rules_of(text))


class LinkDefinitionSpaceTest(unittest.TestCase):
    def test_missing_space_reported(self):
        text = text_of("# Title", "", "[a]:https://example.invalid", "", "See [a].")
        self.assertIn("MD-LINK-DEF-NO-SPACE", rules_of(text))

    def test_space_not_reported(self):
        text = text_of("# Title", "", "[a]: https://example.invalid", "", "See [a].")
        self.assertNotIn("MD-LINK-DEF-NO-SPACE", rules_of(text))

    def test_empty_definition_not_reported(self):
        self.assertNotIn("MD-LINK-DEF-NO-SPACE", rules_of(text_of("# Title", "", "[a]:")))

    def test_fence_ignored(self):
        text = text_of("~~~", "[a]:https://example.invalid", "~~~")
        self.assertNotIn("MD-LINK-DEF-NO-SPACE", rules_of(text))


class InvisibleCharTest(unittest.TestCase):
    NBSP = chr(0x00A0)
    ZWSP = chr(0x200B)

    def test_nbsp_reported(self):
        text = text_of("# Title", "", "Body text" + self.NBSP + " continues.")
        self.assertIn("MD-INVISIBLE", rules_of(text))

    def test_zwsp_reported(self):
        text = text_of("# Title", "", "Body text" + self.ZWSP + " continues.")
        self.assertIn("MD-INVISIBLE", rules_of(text))

    def test_code_ignored(self):
        text = text_of("# Title", "", "~~~", self.NBSP, "~~~")
        self.assertNotIn("MD-INVISIBLE", rules_of(text))

    def test_level_is_warning(self):
        text = text_of("# Title", "", "Body text" + self.NBSP + " continues.")
        finding = next(f for f in all_findings(text) if f.rule == "MD-INVISIBLE")
        self.assertEqual(finding.level, check.WARNING)


class LeadingBlankTest(unittest.TestCase):
    def test_leading_blank_reported(self):
        self.assertIn("MD-LEADING-BLANK", rules_of(text_of("", "", "# Title", "", "Body text.")))

    def test_no_leading_blank(self):
        self.assertNotIn("MD-LEADING-BLANK", rules_of(text_of("# Title", "", "Body text.")))


class FenceInfoTest(unittest.TestCase):
    def test_multiple_tokens_reported(self):
        text = text_of("# Title", "", "~~~python title=demo", "x", "~~~")
        self.assertIn("MD-FENCE-INFO", rules_of(text))

    def test_language_only_not_reported(self):
        text = text_of("# Title", "", "~~~python", "x", "~~~")
        self.assertNotIn("MD-FENCE-INFO", rules_of(text))


class TaskCheckboxTest(unittest.TestCase):
    def test_uppercase_reported(self):
        self.assertIn("MD-TASK-CHECKBOX", rules_of(text_of("# Title", "", "- [X] Done.")))

    def test_lowercase_not_reported(self):
        self.assertNotIn("MD-TASK-CHECKBOX", rules_of(text_of("# Title", "", "- [x] Done.")))

    def test_ordered_uppercase_reported(self):
        self.assertIn("MD-TASK-CHECKBOX", rules_of(text_of("# Title", "", "1. [X] Done.")))

    def test_fence_ignored(self):
        text = text_of("# Title", "", "~~~", "- [X] Done.", "~~~")
        self.assertNotIn("MD-TASK-CHECKBOX", rules_of(text))



class ListMarkerSpaceTest(unittest.TestCase):
    def test_bullet_extra_space_reported(self):
        self.assertIn("MD-LIST-SPACE-MULTI", rules_of(text_of("# Title", "", "-  a")))

    def test_ordered_extra_space_reported(self):
        self.assertIn("MD-LIST-SPACE-MULTI", rules_of(text_of("# Title", "", "1.  a")))

    def test_single_space_not_reported(self):
        self.assertNotIn("MD-LIST-SPACE-MULTI", rules_of(text_of("# Title", "", "- a", "1. b")))

    def test_fence_ignored(self):
        text = text_of("# Title", "", "~~~", "-  a", "~~~")
        self.assertNotIn("MD-LIST-SPACE-MULTI", rules_of(text))



class EmphasisSpacingTest(unittest.TestCase):
    def test_opening_space_reported(self):
        self.assertIn("MD-EMPHASIS-SPACE", rules_of(text_of("# Title", "", "** bold **")))

    def test_closing_space_reported(self):
        self.assertIn("MD-EMPHASIS-SPACE", rules_of(text_of("# Title", "", "**bold **")))

    def test_normal_emphasis_not_reported(self):
        self.assertNotIn("MD-EMPHASIS-SPACE", rules_of(text_of("# Title", "", "**bold** text")))

    def test_inline_code_adjacent_not_reported(self):
        self.assertNotIn(
            "MD-EMPHASIS-SPACE", rules_of(text_of("# Title", "", "- **`TODO` means there is an owner**, with an issue."))
        )

    def test_code_span_ignored(self):
        self.assertNotIn("MD-EMPHASIS-SPACE", rules_of(text_of("# Title", "", chr(96) + "** bold **" + chr(96))))

    def test_fence_ignored(self):
        text = text_of("# Title", "", "~~~", "** bold **", "~~~")
        self.assertNotIn("MD-EMPHASIS-SPACE", rules_of(text))

    def test_level_is_warning(self):
        finding = next(f for f in all_findings(text_of("# Title", "", "** bold **")) if f.rule == "MD-EMPHASIS-SPACE")
        self.assertEqual(finding.level, check.WARNING)



class TableHeaderEmptyTest(unittest.TestCase):
    def test_empty_header_reported(self):
        text = text_of("# Title", "", "|  | b |", "|---|---|", "| 1 | 2 |")
        self.assertIn("MD-TABLE-HEADER-EMPTY", rules_of(text))

    def test_full_header_not_reported(self):
        text = text_of("# Title", "", "| a | b |", "|---|---|", "| 1 | 2 |")
        self.assertNotIn("MD-TABLE-HEADER-EMPTY", rules_of(text))

    def test_fence_ignored(self):
        text = text_of("~~~", "|  | b |", "|---|---|", "~~~")
        self.assertNotIn("MD-TABLE-HEADER-EMPTY", rules_of(text))


class TableLinkRegressionTest(unittest.TestCase):
    def test_link_inside_table_row_is_not_broken(self):
        text = "# t\n\n| Step | Action |\n|---|---|\n| Release | Follow [x.md](x.md) for the release gate |\n"
        findings = all_findings(text)
        self.assertEqual([f.rule for f in findings if f.rule == "MD-LINK-SYNTAX"], [])


if __name__ == "__main__":
    unittest.main()
