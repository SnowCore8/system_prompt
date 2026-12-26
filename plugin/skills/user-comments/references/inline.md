# Inline and Block Comments

This file defines the content, placement, and format of inline and block comments, avoiding comments that restate code, detach from their object, or become so dense that they mislead later readers. After completion, confirm that each comment only adds information the code itself cannot recover and that its placement matches the code it refers to.

Inline comments explain the non-obvious reason next to code; block comments explain the overall constraints of a code section; both only carry information the reader cannot recover from the code itself.

## Content

- A comment must explain the reason, not restate the behavior; a restatement like `// increment i` is preferably eliminated by renaming the identifier or improving the code.
- A comment must record what is not obvious: external constraints, workarounds, unsafe invariants, unexpected boundaries, and measured performance limits; skip language tutorials and familiar content.
- Each comment carries only one idea and must be written as a complete sentence; descriptions state behavior in the present tense, directives use the imperative.
- A code block that needs a comment to explain its shape is preferably extracted into a function of its own; a design note longer than one paragraph must move into documentation and be linked, not copied into code.
- Comment density is decided by how unexpected the content is, not by line count; a file with uniform comment density is as hard to read as one with no comments, and every comment is a maintenance burden.
- Trailing comments are only for short inline notes; **ASCII art, banner separators, and alignment padding must not be used**.

## Placement and format

- An inline comment must sit above or beside the line it explains, indented the same as that line.
- A block comment must sit before the code block it explains, with one blank line between the comment and the explained code.
- Comments must follow the sentence case and punctuation conventions of the language the project uses, and line width obeys the project's `<line-width>` configuration (when unconfigured use the project formatter default; when still undeterminable adopt 100 and mark the assumption).

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | `# Retry once: the gateway resets idle connections.` | Explains the reason the code does not express |
| Bad | `# increment i` | Restates behavior the code already expresses |
| Good | `/* The vendor caps a batch at 500 items. */` | Block comment states an external constraint |
| Bad | A whole-paragraph description wrapped in a decorative border | Lines carry no information and add maintenance burden |
| Boundary | Quoting an upstream English error verbatim, but the explanation uses the project's declared comment language | The quote stays verbatim; the explanation language stays uniform |

## Boundary cases

- When unable to judge whether a comment still expresses the current code's reason, cross-check the code and commit history and treat the code as authoritative; mark unverifiable ones as unverified, and do not keep a speculative comment.
- When the project line-width configuration is unknown, use the project's existing formatter configuration; when there is none, mark the assumption and adopt 100 columns, and state the assumption in the delivery.
