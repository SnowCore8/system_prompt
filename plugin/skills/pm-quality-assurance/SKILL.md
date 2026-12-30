---
name: pm-quality-assurance
description: Plans quality standards, acceptance thresholds, assurance and control activities, defect handling, and corrective actions. Use when defining quality or verifying deliverables. Outputs a quality plan, acceptance records, and CAPA log. Not used for technical testing or architecture sign-off.
---

# Quality Planning and Assurance

Define what quality means for the project, how it will be assured and controlled, who accepts deliverables, and how defects and nonconformance are corrected. The approach aligns with PMBOK 7 quality and delivery performance domains, PRINCE2 7 quality theme, ISO 21500 quality management, and risk-based quality practice.

## Input requirements

- Approved or draft scope, requirements, acceptance criteria, deliverables, and regulatory or contractual quality obligations.
- Organizational quality policies, standards, templates, test and review expectations, and customer or sponsor quality expectations.
- Delivery approach, schedule, supplier quality arrangements, and available quality roles or specialist resources.
- Existing defect, incident, audit, or lessons-learned data relevant to quality risk.
- Missing standards or acceptance thresholds: record the gap, use labeled draft criteria and provisional thresholds, and continue the quality plan; prepare a hard-gate decision packet only when threshold approval is required, never ask a non-gate question, and do not invent compliance.

## Execution steps

1. Establish quality objectives, applicable standards, acceptance thresholds, quality roles, and escalation routes; tailor rigor to deliverable risk, contract, and governance.
2. Translate requirements and acceptance criteria into quality criteria, checklists, review gates, and verification or validation methods; distinguish quality assurance (process-focused) from quality control (deliverable-focused).
3. Plan assurance activities such as reviews, process audits, peer checks, supplier evaluations, and readiness assessments, and control activities such as inspections, tests, demonstrations, measurements, and acceptance reviews.
4. Define the acceptance workflow: acceptance criteria, evidence required, acceptance authority, sign-off record, conditional acceptance rules, and handover to operations.
5. Execute or review quality results: record defects and nonconformance with severity, evidence, root cause, immediate correction, corrective or preventive action (CAPA), owner, and due date.
6. Verify CAPA effectiveness and closure; track quality metrics and trends such as defect density, escaped defects, rework, first-pass acceptance, and audit findings.
7. Escalate systemic quality risk, repeated nonconformance, or inability to meet acceptance criteria; route waivers or scope/schedule changes through `pm-issue-change-control`.

## Output format

- Quality management plan: objectives, standards, roles, assurance and control activities, acceptance workflow, metrics, and reporting cadence.
- Quality criteria and checklists linked to requirements and deliverables; acceptance criteria and verification method for each deliverable.
- Acceptance record and nonconformance or defect log with severity, root cause, CAPA, owner, due date, status, and verification evidence.
- Quality status summary or trend report including open critical defects, rework, audit findings, waiver status, and actions.

## Boundaries and error handling

- Do not implement technical tests, choose architecture, or sign technical acceptance on behalf of the accountable technical authority; specify quality evidence and acceptance governance.
- Do not waive acceptance criteria, regulatory requirements, or contractual quality obligations without an authorized decision and recorded risk acceptance or change.
- Do not fabricate test results, audit findings, or sign-offs; when evidence is missing, report it as unverified and record a validation action or evidence owner instead of asking the user.
- Do not treat a sample-based check as full coverage; state sampling basis, limitations, and residual risk.
- Do not convert quality issues into individual blame; focus on process, evidence, root cause, and corrective action while respecting privacy.

## References

- [references/quality-plan.md](references/quality-plan.md): read when defining quality standards, assurance and control activities, and acceptance authority.
- [references/defect-capa.md](references/defect-capa.md): read when recording defects, nonconformance, root cause, and corrective actions.
