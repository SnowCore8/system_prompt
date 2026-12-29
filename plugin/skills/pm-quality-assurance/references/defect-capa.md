# Defects, Nonconformance, and CAPA

## Classification and severity

| Severity | Example impact | Expected handling |
|---|---|---|
| Critical | Safety, regulatory breach, data loss, or core outcome blocked | Immediate containment, escalation, owner assigned, resolution before acceptance unless authorized waiver |
| Major | Key requirement or milestone acceptance criterion fails | Fix before acceptance or obtain approved workaround and risk acceptance |
| Minor | Limited impact with acceptable workaround | Schedule correction and verify at agreed checkpoint |
| Observation | No current noncompliance but improvement opportunity | Record and address through improvement or lessons if worthwhile |

## Defect record fields

- ID, title, date found, source (test, review, audit, stakeholder, production), deliverable and version, requirement or criterion, environment, and evidence.
- Severity, impact, likelihood if not fixed, owner, due date, status, and linked risk or issue record.
- Immediate containment or workaround, root cause (when known), correction, corrective action, preventive action, and verification method.
- Closure evidence and approver; reopened reason if the defect recurs.

## Root cause and CAPA

- Separate containment from correction and from prevention; stopping the immediate symptom does not prove the cause is fixed.
- Use a simple structured method such as five whys or cause-and-effect analysis for significant or recurring issues; record the evidence rather than a guess.
- Corrective action addresses the cause in the process, specification, supplier arrangement, or quality system; preventive action addresses similar future work or other deliverables.
- Define effectiveness measures and a follow-up check date; close CAPA only after evidence shows the action worked.
- Track aging and repeat defects; escalate systemic patterns to governance and lessons learned.

## Example (illustrative)

During acceptance testing of `D-2.4`, 3 of 50 reports show a date-format mismatch for one locale. Defect `DEF-018` is Major, rooted in a missing locale validation rule. Containment is a script correction for the test data; correction updates the validation rule; preventive action adds locale cases to the peer-review checklist. Effectiveness is verified by rerunning the 50-case set and two future reports before closure.
