# Review Output Format

Use the following structure to output the review conclusion. When content is insufficient, omit empty subsections and state the reason; do not keep uninformative placeholders.

```markdown
# Skill review: <pass | needs fixes | undecidable>

## Conclusion and scope
<Conclusion, judgment basis, and the scope of skill and resource files read.>

## Admission and evidence levels
- Target purpose and required evidence level:
- Gates: G1 Structure and discoverability / G2 Security boundary / G3 Side-effect control / G4 Execution and reproducibility / G5 Licensing and provenance
- Evidence level and declaration cap:
- Scoring dimensions and quality judgment:

## Findings

### [blocking | major | minor | informational | pending decision] <issue title>
- Location:
- Evidence:
- Observation:
- Expectation:
- Impact:
- Suggested fix:
- Verification:

## Trigger matrix
| Use case | Type | Expected | Observed | Result |
| --- | --- | --- | --- | --- |
| ... | should-trigger / should-not-trigger | ... | ... | ... |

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
- Admission and evidence levels state each gate's conclusion and reference location; when any gate fails, the conclusion must not be pass; the evidence level corresponds to actual run evidence, and unrun items are marked unrun.
- Findings are sorted from high to low level; location goes to file and line number, and evidence quotes the minimal necessary fragment, without pasting the whole file or log.
- Level judgment: blocking affects installation, execution, or a security red line; major affects key rules, triggers, or evidence validity; minor affects local completeness or maintainability; informational and pending decision are not treated as defects but must be kept.
- The trigger matrix lists at least two should-trigger and one should-not-trigger use case; when the model cannot run, write unrun and the reason in "Observed/Result".
- Mechanical checks list the actual commands, exit codes, and summary; a passing format is not written as semantic passing.
- Uncovered files, unrun verifications, missing specifications, or specification conflicts must be listed separately, not covered by "completed".
- Matters needing the user's decision state the options, impact, and recommendation; do not make irreversible decisions for the user.
