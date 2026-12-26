# Formatting and Line Width

This file defines tool uniqueness, line width, and implementation discipline, avoiding multiple formatters rewriting each other, manual line wrapping being overwritten, or style changes mixed into behavior changes. After completion, confirm that every file class has one locked formatter and that pure-formatting commits contain only that command.

## Formatter and line width

- Every file class must configure exactly one formatter; configuration must live in the repository, and the tool version must be locked in the hooks or CI the repository actually uses; two formatters rewriting the same file produce an endless change loop.
- Line width must be set once and read from formatter or linter configuration (e.g., `<line-width>`; when unconfigured, adopt the formatter default and record it; when still undeterminable, adopt 100 and mark the assumption); do not set it per file or per author.
- String literals, URLs, hashes, and data tables must not be split; splitting changes meaning; lines the formatter cannot split must stay long and the exception recorded; **do not relax line width project-wide for them**.
- Quotes, semicolons, indentation, and trailing commas must be decided in configuration, not in code; when a value is disputed, treat it as a project-level configuration change, not an inline override in a single file.

## Imports and block structure

- Imports must be grouped as standard library, third-party, project; sorted within groups, blank line between groups; wildcard imports prohibited.
- Block structure must stay flat: one statement per line; brace-optional styles must still use braces; use early return instead of else after return; when nesting exceeds three levels, extract to functions, per the safe techniques of `user-implementation`.

## Repository-level configuration and verification

- When the repository uses GitHub Actions, include the YAML under `.github/workflows/` and `.github/actions/` in the repository formatter and verify event names, expressions, `uses` references, and shell steps with actionlint; verify `action.yml`, `dependabot.yml`, and `release.yml` against available schemas; other CI platforms verify with equivalent configuration.
- The repository must use `.gitattributes` to unify text line endings to LF and mark generated trees and vendored third-party trees as excluded from diff and language statistics.

## Implementation discipline

- Whitespace must be left to the formatter; do not wrap, align, or indent manually; manual edits are undone by the next run and only produce review noise in the meantime.
- The repository must commit `.editorconfig` setting UTF-8, LF line endings, and final-newline; editors reordering files by their own settings is the most common cause of mixed diffs.
- When the project has CI, enforcement must land in both CI verification mode and local write mode, using the same locked command; without CI, run the same locked command before committing.
- A style change is a code change: it must land as one well-scoped change, without behavior changes mixed in; mixed changes must first be split into two commits.
- Reformatting must be limited to files touched by this change; do not format unrelated files.
- A formatter version upgrade reorders unrelated files and must land as an independent change, reviewed separately from feature changes.
- Generated directories, vendored third-party directories, and build output directories must be excluded from formatting and lint by configuration, per `user-code-style` references/generated.md.

## Commit message discipline

- The description of a pure-formatting change contains only the formatter command and nothing else.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | `ruff format` hooked into pre-commit, version locked in configuration | The machine adjudicates whitespace; humans review logic |
| Bad | Verbally requiring Black style in review, or manually wrapping to 120 columns | Verbal rules have no force; manual wrapping gets re-merged |
| Boundary | Line width set to 100 in configuration; an over-long URL stays long with the exception recorded | Single value; the long-line exception does not change the project line width |

## Boundary cases

- When it cannot be confirmed which formatter the project uses or whether its version is locked, check configuration and hooks first; when still unconfirmable, record the gap; **do not designate a second formatter ad hoc**.
- When it cannot be confirmed whether a change is pure formatting, review it as a behavior change and require splitting.
