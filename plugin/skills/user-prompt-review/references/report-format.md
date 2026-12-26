# Review Output Format

Use the following structure to output the review conclusion. When content is insufficient, omit empty subsections and state the reason; do not keep uninformative placeholders.

```markdown
# Prompt review: <pass | needs fixes | undecidable>

## Conclusion and scope
<Conclusion, judgment basis, and the scope of prompt and resource files read.>

## Findings

### [blocking | major | minor | informational | pending decision] <issue title>
- Location:
- Evidence:
- Observation:
- Expectation:
- Impact:
- Suggested fix:
- Verification:

## Review use cases
| Use case | Type | Expected | Observed | Result |
| --- | --- | --- | --- | --- |
| ... | normal / boundary / failure / injection | ... | ... | ... |

## Mechanical checks
- Commands and exit codes:
- Output summary:
- Unrun items:

## Coverage and gaps
- Files fully read:
- Uncovered objects and reasons:
- Unverified assumptions:

## Fixes and regression
<Write "review only" when no fix was executed; when fixes were executed, list the modification locations and rerun results.>
```

## Filling requirements

- The conclusion states first whether it is deliverable; when undecidable, state the missing evidence or run environment clearly, and do not write a vague "basically usable".
- Findings are sorted from high to low level; location goes to file and line number, and evidence quotes the minimal necessary fragment, without pasting the whole file or log.
- Level judgment: blocking affects a security red line or directly causes privilege escalation; major affects key rules, the output contract, injection defenses, or evidence validity; minor affects local completeness or maintainability; informational and pending decision are not treated as defects but must be kept.
- Review use cases cover normal, boundary, failure, and injection samples; when model evaluation cannot run, write unrun and the reason in "Observed/Result".
- Mechanical checks list the actual commands, exit codes, and summary; a passing format is not written as semantic passing.
- Uncovered files, unrun verifications, missing specifications, or specification conflicts must be listed separately, not covered by "completed".
- Matters needing the user's decision state the options, impact, and recommendation; do not make irreversible decisions for the user.
