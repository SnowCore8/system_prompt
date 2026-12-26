"""Main format validation flow: aggregates all rule detection results."""

from __future__ import annotations

import re
from pathlib import Path

from markdown_lint.blocks import (
    find_atx_closing_hashes,
    find_blocks_without_blank_after,
    find_blocks_without_blank_before,
    find_emphasis_spacing,
    find_emphasis_style_mismatch,
    find_fence_info_issues,
    find_fence_style_mismatch,
    find_headings_with_extra_space,
    find_hr_style_mismatch,
    find_indented_code_blocks,
    find_indented_headings,
    find_invisible_chars,
    find_leading_blank,
    find_list_marker_extra_space,
    find_long_blank_runs,
    find_multiple_h1,
    find_ordered_list_mismatch,
    find_quote_marker_space,
    find_setext_headings,
    find_table_empty_header,
    find_task_checkbox_case,
)
from markdown_lint.constants import (
    BLOCK_START_RE,
    ERROR,
    SUGGESTION,
    WARNING,
)
from markdown_lint.links import (
    check_anchors,
    find_definitions_without_space,
    find_empty_link_definitions,
    find_link_definitions,
    find_unclosed_inline_html,
    find_undefined_link_refs,
    find_used_link_labels,
    is_external_link,
)
from markdown_lint.model import Doc, Finding, Heading
from markdown_lint.paths import resolve_reference
from markdown_lint.text import strip_inline_code, strip_quote_prefix

__all__ = ["check_anchors", "check_format"]


def check_format(doc: Doc, base: Path) -> list[Finding]:
    """Validate the Markdown format and return all findings."""
    findings: list[Finding] = []

    if doc.has_bom:
        findings.append(
            Finding(
                WARNING,
                "MD-BOM",
                1,
                "File starts with a BOM",
                "A BOM makes some editors or renderers treat the first-line heading as plain text",
                "Save as UTF-8 without a BOM",
            )
        )
    if doc.mixed_eol_line:
        findings.append(
            Finding(
                WARNING,
                "MD-EOL",
                doc.mixed_eol_line,
                "Mixed use of CRLF, LF, or CR line endings",
                "Inconsistent line endings increase diff noise, and some tools handle different line endings differently",
                "Unify to LF line endings",
            )
        )

    leading_blank = find_leading_blank(doc)
    if leading_blank is not None:
        findings.append(
            Finding(
                SUGGESTION,
                "MD-LEADING-BLANK",
                leading_blank,
                "Blank line at the start of the file",
                "Having the first content block not on line 1 shifts line numbers against tool output, adding noise for reading and locating",
                "Delete the blank line at the start of the file",
            )
        )
    for line, names in find_invisible_chars(doc):
        findings.append(
            Finding(
                WARNING,
                "MD-INVISIBLE",
                line,
                "Contains invisible characters: " + ", ".join(names),
                "Invisible characters make search, copy, and diff results unpredictable, and cannot be located by eye",
                "Replace with a normal space or delete the character",
            )
        )

    for line, label in find_definitions_without_space(doc):
        findings.append(
            Finding(
                SUGGESTION,
                "MD-LINK-DEF-NO-SPACE",
                line,
                f"Link definition missing a space after the colon: {label}",
                "Writing the address directly after the colon is legal but inconsistent with other definitions in the same file, and is more error-prone for bulk replacement and reading",
                "Add a space after the colon",
            )
        )

    defined, duplicate_defs = find_link_definitions(doc)
    for line, label in duplicate_defs:
        findings.append(
            Finding(
                WARNING,
                "MD-LINK-DEF-DUP",
                line,
                f"Duplicate link reference definition: {label}",
                "For same-name definitions the first takes effect and later ones are ignored; editing the wrong place has no effect",
                "Delete the extra definitions, keep only one",
            )
        )
    for line, label in find_empty_link_definitions(doc):
        findings.append(
            Finding(
                WARNING,
                "MD-LINK-DEF-EMPTY",
                line,
                f"Link definition missing a target address: {label}",
                "When a definition has no target, links referencing it do not resolve, and the renderer may display the brackets literally",
                "Add the target address: `[label]: address`",
            )
        )
    for line, text in find_undefined_link_refs(doc, defined):
        findings.append(
            Finding(
                WARNING,
                "MD-LINK-REF",
                line,
                f"Link reference label is undefined: {text}",
                "When a label has no definition, the renderer outputs the brackets literally and the link does not resolve",
                "Add a line `[label]: address`, or change to an inline link `[text](address)`",
            )
        )

    used_labels = find_used_link_labels(doc)
    for label, line in defined.items():
        if label in used_labels:
            continue
        findings.append(
            Finding(
                SUGGESTION,
                "MD-LINK-DEF-UNUSED",
                line,
                f"Link definition is not referenced: {label}",
                "Unused definitions only add maintenance burden, and nobody notices when addresses change",
                "Delete this line, or add a reference that uses it",
            )
        )

    for line, label, target, is_image in doc.links:
        kind = "image" if is_image else "link"
        if not label.strip():
            findings.append(
                Finding(
                    WARNING,
                    "MD-LINK-EMPTY",
                    line,
                    f"{kind} missing text: {target or 'empty address'}",
                    "A link without text is invisible on the page, and readers cannot tell where it points",
                    "Add link text; use an alt description for decorative images",
                )
            )
        elif label != label.strip():
            findings.append(
                Finding(
                    SUGGESTION,
                    "MD-LINK-TEXT-SPACE",
                    line,
                    f"{kind} text has leading or trailing whitespace: {label.strip()}",
                    "Leading or trailing whitespace enters the clickable area and looks like a typesetting error",
                    "Delete the leading or trailing whitespace of the text",
                )
            )
        if not target.strip():
            findings.append(
                Finding(
                    WARNING,
                    "MD-LINK-EMPTY",
                    line,
                    f"{kind} missing an address: {label or 'empty text'}",
                    "An empty address does nothing when clicked, which is equivalent to a dead link",
                    "Add the target address, or remove the link syntax and keep only the text",
                )
            )
        elif not is_external_link(target) and not resolve_reference(target, base):
            findings.append(
                Finding(
                    WARNING,
                    "MD-LINK-TARGET",
                    line,
                    f"{kind} target does not exist: {target}",
                    "A wrong relative path renders as a dead link, while Markdown reports no error",
                    f"Change to the actual path (base directory {base}), or change to an external link",
                )
            )

    for line, name in find_unclosed_inline_html(doc):
        findings.append(
            Finding(
                WARNING,
                "MD-INLINE-HTML",
                line,
                f"Inline tag <{name}> is not closed",
                "When a tag is not closed, it affects the styling of subsequent content, while Markdown reports no error",
                f"Add </{name}>, or delete the tag and keep only the text",
            )
        )

    for line in doc.unclosed_html_inline:
        findings.append(
            Finding(
                WARNING,
                "MD-HTML-COMMENT",
                line,
                "Inline HTML comment is not closed",
                "When there is no `-->` after `<!--`, the comment content is displayed literally on the page",
                "Add -->, or delete this comment",
            )
        )

    if doc.unclosed_raw_html:
        line, tag = doc.unclosed_raw_html
        findings.append(
            Finding(
                ERROR,
                "MD-HTML-BLOCK",
                line,
                f"<{tag}> block is not closed",
                f"An unclosed <{tag}> swallows everything to the end of the file, and the following headings and body text are all not rendered",
                f"Add </{tag}>",
            )
        )

    for line in doc.list_marker_space:
        findings.append(
            Finding(
                WARNING,
                "MD-LIST-SPACE",
                line,
                "Missing a space after the list marker, so it does not form a list item",
                "CommonMark requires at least one space after `-`, `*`, `+`, or `1.`; otherwise the whole line renders as a paragraph",
                "Add a space after the marker",
            )
        )

    for line, snippet in doc.broken_links:
        findings.append(
            Finding(
                WARNING,
                "MD-LINK-SYNTAX",
                line,
                f"Link syntax did not take effect, the whole segment is treated as text: {snippet}",
                "When parentheses are unclosed, the address contains spaces, or heading quotes are unmatched, the whole segment degrades to text and the page shows brackets",
                "Check that parentheses and quotes are paired; when the address contains spaces, wrap it in angle brackets: `[text](<my file.md>)`",
            )
        )

    for line in find_long_blank_runs(doc):
        findings.append(
            Finding(
                WARNING,
                "MD-BLANK-RUN",
                line,
                "Multiple consecutive blank lines",
                "One blank line is enough to separate paragraphs; extra blank lines are just holes in the file, easy to delete wrongly or too much when editing",
                "Delete until only one blank line remains",
            )
        )

    if doc.unclosed:
        start, info, mark = doc.unclosed
        findings.append(
            Finding(
                ERROR,
                "MD-FENCE",
                start,
                f"Unclosed code fence ({mark * 3} {info})",
                "An unclosed fence treats all subsequent content as code, breaking headings and lists",
                f"Add a line {mark * 3} at the end of the fence",
            )
        )

    for start, _end, info in doc.fences:
        if info:
            continue
        findings.append(
            Finding(
                SUGGESTION,
                "MD-FENCE-LANG",
                start,
                "Code fence has no language marker",
                "Without a language marker the renderer cannot highlight, and readers cannot tell the code type",
                "Add a language after the fence, e.g. ```python",
            )
        )

    for line, mark in find_fence_style_mismatch(doc):
        findings.append(
            Finding(
                SUGGESTION,
                "MD-FENCE-STYLE",
                line,
                f"Inconsistent code fence style: also used {mark * 3}",
                "Mixing two fence styles in one file makes the source style inconsistent",
                "Use one fence style consistently: ``` or ~~~",
            )
        )

    for line, info in find_fence_info_issues(doc):
        findings.append(
            Finding(
                SUGGESTION,
                "MD-FENCE-INFO",
                line,
                f"Code fence info string contains multiple markers: {info}",
                "Highlighting is most stable when the info string contains only the language; extra parameters are treated as the language name by some renderers",
                "Keep only one language marker",
            )
        )
    for line in find_indented_code_blocks(doc):
        findings.append(
            Finding(
                SUGGESTION,
                "MD-CODE-INDENTED",
                line,
                "Indented code block",
                "Indented code blocks cannot be annotated with a language, the renderer does not highlight them, and they are easily confused with list continuation indentation",
                "Change to a fenced code block and annotate the language (three backticks plus the language name)",
            )
        )

    prev: Heading | None = None
    for heading in doc.headings:
        if prev and heading.level > prev.level + 1:
            findings.append(
                Finding(
                    WARNING,
                    "MD-HEAD-JUMP",
                    heading.line,
                    f"Heading level jump h{prev.level} → h{heading.level}",
                    "Skipping levels disrupts the table of contents structure, and readers cannot tell the hierarchy",
                    f"Change to h{prev.level + 1}, or fill in the intermediate levels",
                )
            )
        prev = heading

    if doc.heading_starts_deep:
        heading = doc.heading_starts_deep
        findings.append(
            Finding(
                WARNING,
                "MD-HEAD-START",
                heading.line,
                f"The first heading is h{heading.level}, not h1",
                "When the whole document has no level-1 heading, the table of contents lacks a top-level entry, and subsequent levels shift accordingly",
                "Change the first heading to `#`, and raise the remaining levels accordingly",
            )
        )

    for heading in find_setext_headings(doc):
        findings.append(
            Finding(
                SUGGESTION,
                "MD-HEAD-SETEXT",
                heading.line,
                f"Underline-style (setext) heading: {heading.text}",
                "Underline-style headings are hard to distinguish from horizontal rules and front matter, and easily become plain text when rewritten or moved",
                "Change to an ATX heading: # heading",
            )
        )
    for line, text in find_atx_closing_hashes(doc):
        findings.append(
            Finding(
                SUGGESTION,
                "MD-HEAD-CLOSING",
                line,
                f"Heading ends with closing #: {text}",
                "Closing # does not render but remains when copying or rewriting, and is confused with the heading text",
                "Delete the closing # at the end of the heading",
            )
        )
    extra_h1 = find_multiple_h1(doc)
    if extra_h1:
        findings.append(
            Finding(
                WARNING,
                "MD-HEAD-MULTI-H1",
                extra_h1[0].line,
                f"The file has {len(extra_h1) + 1} level-1 headings",
                "Multiple level-1 headings make it impossible for the table of contents and in-page anchors to determine a unique entry, and readers cannot tell the document boundary",
                "Keep one level-1 heading, demote the rest to level-2 headings, or split into multiple files",
            )
        )

    parsed_table_lines: set[int] = set()
    for token in doc.tokens:
        if token.type == "tr_open" and token.map:
            parsed_table_lines.add(token.map[0] + 1)
    skip_table = doc.code_lines | doc.html_lines
    run: list[int] = []
    for i, raw_line in enumerate(doc.raw + [""], 1):
        stripped = strip_inline_code(strip_quote_prefix(raw_line)).strip()
        is_pipe_row = (
            i <= len(doc.raw) and i not in skip_table and stripped.startswith("|")
        )
        if is_pipe_row:
            run.append(i)
            continue
        if len(run) >= 2 and not any(n in parsed_table_lines for n in run):
            findings.append(
                Finding(
                    WARNING,
                    "MD-TABLE-BROKEN",
                    run[0],
                    f"These {len(run)} lines look like a table but were not parsed as one",
                    "When the separator row is missing columns, dashes, or contains illegal characters, the whole table degrades to a paragraph and the pipes are displayed literally",
                    "The separator row must have the same number of columns as the header, each column at least three -, e.g. `| --- | --- |`",
                )
            )
        run = []

    for table in doc.tables:
        cols = table.cols
        if len(set(cols)) > 1:
            expected = max(set(cols), key=cols.count)
            findings.append(
                Finding(
                    WARNING,
                    "MD-TABLE-COLS",
                    table.start,
                    f"Table column count is inconsistent: {cols}",
                    "When the column count does not match, extra cells are dropped and the rendered result differs from the source",
                    f"Unify to {expected} columns, add or remove the extra cells",
                )
            )

    for line in find_table_empty_header(doc):
        findings.append(
            Finding(
                SUGGESTION,
                "MD-TABLE-HEADER-EMPTY",
                line,
                "The header has empty cells",
                "An empty header renders as a blank column, readers cannot tell what the column means, and column-count checks are hard to locate",
                "Add the column name, or delete the column and its separator",
            )
        )

    for line in doc.unclosed_inline:
        findings.append(
            Finding(
                WARNING,
                "MD-INLINE-CODE",
                line,
                "Inline code backticks are not paired",
                "A lone ` is rendered as a literal, and the following content does not display as code",
                "Pair the backticks, or use an escaped \\` for a literal",
            )
        )

    if doc.unclosed_html:
        findings.append(
            Finding(
                ERROR,
                "MD-HTML-COMMENT",
                doc.unclosed_html,
                "HTML comment is not closed",
                "An unclosed <!-- swallows everything to the end of the file, and the following headings and body text are all not rendered",
                "Add --> at the end of the comment",
            )
        )

    for line, marker in find_emphasis_spacing(doc):
        findings.append(
            Finding(
                WARNING,
                "MD-EMPHASIS-SPACE",
                line,
                f"Whitespace inside emphasis markers: {marker}",
                "When there is a space between the marker and the text, CommonMark does not parse it as emphasis, and the asterisks are displayed literally",
                "Delete the whitespace inside the markers",
            )
        )

    for line, marker in doc.unclosed_emphasis:
        findings.append(
            Finding(
                WARNING,
                "MD-EMPHASIS",
                line,
                f"Emphasis markers {marker} are not paired",
                "Unpaired markers are displayed as literal symbols; readers see asterisks instead of bold",
                f"Pair the {marker}, or use an escaped \\{marker[0]} for a literal",
            )
        )

    for line, label, mark in find_emphasis_style_mismatch(doc):
        findings.append(
            Finding(
                SUGGESTION,
                "MD-EMPHASIS-STYLE",
                line,
                f"Inconsistent {label} style: also used {mark}",
                "Mixing two marker styles in one file makes the source style inconsistent",
                f"Use one {label} marker style consistently",
            )
        )

    for line in doc.missing_heading_space:
        findings.append(
            Finding(
                WARNING,
                "MD-HEAD-SPACE",
                line,
                "Missing a space after the `#`, so it does not form a heading",
                "CommonMark requires at least one space after #; otherwise the whole line renders as a normal paragraph and does not appear in the table of contents",
                "Add a space after the #",
            )
        )

    for line in find_headings_with_extra_space(doc):
        findings.append(
            Finding(
                WARNING,
                "MD-HEAD-MULTI-SPACE",
                line,
                "The heading's `#` is followed by multiple spaces",
                "Multiple spaces do not affect rendering, but an inconsistent space count in one file makes the source look careless",
                "Change to one space",
            )
        )

    for line in find_indented_headings(doc):
        findings.append(
            Finding(
                SUGGESTION,
                "MD-HEAD-INDENT",
                line,
                "The heading is indented",
                "Heading indentation does not participate in list hierarchy, it only makes the source structure look inconsistent",
                "Move the heading to the start of the line",
            )
        )

    for line in find_quote_marker_space(doc):
        findings.append(
            Finding(
                SUGGESTION,
                "MD-QUOTE-SPACE",
                line,
                "Missing a space after the quote marker",
                "`>text` renders, but it is inconsistent with `> text` in the same file",
                "Add a space after the >",
            )
        )

    for line, text in doc.duplicate_headings:
        findings.append(
            Finding(
                WARNING,
                "MD-HEAD-DUP",
                line,
                f"Duplicate heading: {text}",
                "Same-name headings have conflicting anchors; the table of contents and in-page jumps only land on the first",
                "Change to distinguishable headings, or demote the second to body text",
            )
        )

    for heading in doc.headings:
        if heading.markup in ("=", "-"):
            continue
        if heading.line >= len(doc.raw):
            continue
        next_line = strip_quote_prefix(doc.raw[heading.line]).strip()
        if not next_line or BLOCK_START_RE.match(next_line):
            continue
        findings.append(
            Finding(
                SUGGESTION,
                "MD-HEAD-BLANK-AFTER",
                heading.line,
                "Missing a blank line after the heading",
                "When a heading is immediately followed by body text, the source is hard to read, and some table-of-contents generators merge the following content into the heading",
                "Add a blank line after the heading",
            )
        )

    for heading in doc.headings:
        if not heading.text:
            findings.append(
                Finding(
                    WARNING,
                    "MD-HEAD-EMPTY",
                    heading.line,
                    "The heading is empty",
                    "An empty heading shows as a blank line in the table of contents, and readers cannot tell what this section is about",
                    "Add the heading text, or delete this line",
                )
            )

    prev_line = 0
    prev_depth = 0
    markers_by_depth: dict[tuple[int, bool], tuple[str, int]] = {}
    for line, depth, ordered, marker, start in doc.list_markers:
        if line > prev_line + 1 or depth < prev_depth:
            markers_by_depth.clear()
        key = (depth, ordered)
        seen = markers_by_depth.get(key)
        if seen and seen[0] != marker:
            findings.append(
                Finding(
                    WARNING,
                    "MD-LIST-MARKER",
                    line,
                    f"Inconsistent list markers in the same segment: depth {depth} uses {seen[0]} and {marker}",
                    "Different markers are parsed into multiple parallel lists, and the spacing and subsequent numbering break",
                    f"Use {seen[0]} consistently",
                )
            )
        else:
            markers_by_depth[key] = (marker, line)
        prev_line, prev_depth = line, depth
        if ordered and start not in (None, 1):
            findings.append(
                Finding(
                    WARNING,
                    "MD-LIST-START",
                    line,
                    f"The ordered list starts numbering at {start}",
                    "After rewriting or adding/removing items, the numbering does not match the actual order, and readers interpret priority by the numbering",
                    "Change to start at 1, or explain in the body text that this continues the previous numbering",
                )
            )

    declared_items = {line for line, _ in doc.list_items}
    inline_first_lines = {
        token.map[0] + 1
        for token in doc.tokens
        if token.type == "inline" and token.map
    }
    for line in declared_items:
        if line in inline_first_lines:
            continue
        if not 0 < line <= len(doc.raw):
            continue
        if re.match(r"^\s*(?:[-*+]|\d+[.)])\s*$", doc.raw[line - 1]):
            findings.append(
                Finding(
                    WARNING,
                    "MD-LIST-EMPTY",
                    line,
                    "The list item has no content",
                    "An empty list item renders only a symbol, and readers will think something was omitted",
                    "Add the content, or delete this line",
                )
            )

    for line, previous, number in find_ordered_list_mismatch(doc):
        findings.append(
            Finding(
                WARNING,
                "MD-LIST-ORDER",
                line,
                f"Ordered list numbering is not continuous: {number} follows {previous}",
                "Numbering jumps make readers interpret the order by the numbering, while the renderer still shows the sequence by position",
                f"Change to {previous + 1}, or separate the new list from the previous segment with body text or a heading",
            )
        )
    for line in find_list_marker_extra_space(doc):
        findings.append(
            Finding(
                SUGGESTION,
                "MD-LIST-SPACE-MULTI",
                line,
                "Multiple spaces after the list marker",
                "Multiple spaces change the indentation baseline of the list content; sibling items look aligned but are at different actual levels",
                "Change to one space",
            )
        )
    for line in find_task_checkbox_case(doc):
        findings.append(
            Finding(
                SUGGESTION,
                "MD-TASK-CHECKBOX",
                line,
                "The task list check marker uses an uppercase X",
                "Most renderers only recognize lowercase [x]; uppercase [X] may not show as completed",
                "Change to lowercase [x]",
            )
        )

    indent_by_depth: dict[int, int] = {}
    prev_depth = 0
    for line, depth in doc.list_items:
        if not 0 < line <= len(doc.raw):
            continue
        raw_line = doc.raw[line - 1]
        indent = len(raw_line) - len(raw_line.lstrip())
        if depth < prev_depth:
            for stale in [d for d in indent_by_depth if d > depth]:
                del indent_by_depth[stale]
        if depth > 1:
            sibling = indent_by_depth.get(depth)
            if sibling is not None and sibling != indent:
                findings.append(
                    Finding(
                        WARNING,
                        "MD-LIST-INDENT",
                        line,
                        f"Sibling list items have inconsistent indentation: {sibling} and {indent}",
                        "When sibling indentation differs, the parser may demote the later item to body text or promote it to the previous level",
                        f"Unify to {sibling} spaces",
                    )
                )
        indent_by_depth[depth] = indent
        prev_depth = depth

    parsed_lines = {line for line, _ in doc.list_items}
    skip = doc.code_lines | doc.html_lines
    for i, raw_line in enumerate(doc.raw, 1):
        if i in skip or i in parsed_lines:
            continue
        if not re.match(r"^\s{4,}(?:[-*+]|\d+[.)])\s+\S", raw_line):
            continue
        findings.append(
            Finding(
                WARNING,
                "MD-LIST-INDENT",
                i,
                "Indentation is too deep, this line was not treated as a list item",
                "The parser merges indentation of more than 4 spaces into the previous item's body text, the list structure is lost, and the - sign is displayed literally",
                "Reduce the indentation to 2–4 spaces, or align with the previous item",
            )
        )

    for i, line in enumerate(doc.raw, 1):
        if i in skip:
            continue
        if line != line.rstrip():
            findings.append(
                Finding(
                    WARNING,
                    "MD-TRAILING-WS",
                    i,
                    "Trailing whitespace",
                    "In Markdown, two trailing spaces force a line break; extra whitespace can unexpectedly change the rendering",
                    "Delete the trailing whitespace",
                )
            )
        if "\t" in line:
            findings.append(
                Finding(
                    WARNING,
                    "MD-TAB",
                    i,
                    "Contains tabs",
                    "Tab width varies by renderer, and indentation will be misaligned",
                    "Change to spaces",
                )
            )

    for line, label in find_blocks_without_blank_before(doc):
        findings.append(
            Finding(
                SUGGESTION,
                "MD-BLANK-BEFORE-BLOCK",
                line,
                f"Missing a blank line before the {label}",
                "When a block directly follows the previous paragraph, the source is hard to read, and some renderers may merge the two blocks",
                "Add a blank line before the block",
            )
        )

    for line, label in find_blocks_without_blank_after(doc):
        findings.append(
            Finding(
                SUGGESTION,
                "MD-BLANK-AFTER-BLOCK",
                line,
                f"Body text directly follows the {label}",
                "When there is no blank line after a block, the source is hard to read, and a list or quote may treat the next line as a continuation",
                "Add a blank line after the block",
            )
        )

    for line, mark in find_hr_style_mismatch(doc):
        findings.append(
            Finding(
                SUGGESTION,
                "MD-HR-STYLE",
                line,
                f"Inconsistent horizontal rule style: also used {mark}",
                "Mixing different horizontal rules in one file makes the source style inconsistent",
                "Use one horizontal rule style consistently: ---, ***, or ___",
            )
        )

    if doc.text.endswith("\n\n"):
        findings.append(
            Finding(
                WARNING,
                "MD-FINAL-BLANK",
                len(doc.raw),
                "The file has extra blank lines at the end",
                "The file already ends with a newline; keeping a blank line only adds diff noise",
                "Delete the extra trailing blank lines, keep only one newline",
            )
        )

    if not doc.text.endswith("\n"):
        findings.append(
            Finding(
                ERROR,
                "MD-FINAL-NEWLINE",
                len(doc.raw),
                "The file is missing a trailing newline",
                "The POSIX text convention requires files to end with a newline; otherwise appended content sticks to the last line",
                "Add a newline at the end of the file",
            )
        )

    return findings
