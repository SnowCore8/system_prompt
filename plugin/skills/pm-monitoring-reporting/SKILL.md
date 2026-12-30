---
name: pm-monitoring-reporting
description: Monitors KPIs, baselines, variance, forecasts, and trends and produces evidence-based RAG status reports and project health reviews. Use when reporting progress or reviewing project health. Outputs measurement plan, status report, and action list. Not used for plan creation or change approval.
---

# Monitoring, Control, and Reporting

Measure performance against approved baselines, distinguish facts from forecasts, assign evidence-based RAG status, and communicate exceptions and decisions clearly. The approach aligns with PMBOK 7 measurement and project work domains, PRINCE2 7 progress theme, ISO 21500 monitoring and control, and earned value and flow measurement practice.

## Input requirements

- Approved baselines, KPI definitions, reporting template, RAG thresholds, tolerances, governance cadence, and decision rights.
- Actual progress, cost, resource, quality, risk, change, and benefit data with status date, source, owner, and measurement method.
- Forecast inputs including remaining work, productivity, dependencies, vendor commitments, open issues, and known risks.
- Prior status reports, action logs, decision logs, and audit or review findings for trend and closure verification.
- Missing, delayed, or conflicting data: mark as unavailable or unverified, state the explicit assumption used for a draft status or scenario, and continue with verified evidence and next actions; never ask the user a non-gate question, do not fill gaps with optimistic guesses, and do not stop the report.

## Execution steps

1. Determine reporting requirements for each audience from governance and artifacts: purpose, measures, RAG definitions, template, cadence, distribution authority, and level of detail; when missing, use a sensible default, record the assumption, and proceed.
2. Define or review the measurement plan: KPI, formula or rule, unit, data source, collection owner, frequency, status date, baseline or target, threshold, and data-quality check.
3. Collect and verify actuals against the source of truth; reconcile conflicting figures, label estimates and forecasts, and record data limitations or delays.
4. Analyze variance and forecast: milestones, critical path or flow, schedule, cost or earned value, scope, quality, resources, risks, issues, changes, and benefits; use ranges and confidence where uncertainty is material.
5. Assign RAG status using the agreed thresholds and evidence; document why the color was chosen, what changed since the last report, and what recovery or decision is required; mark the color provisional when thresholds are assumed.
6. Produce the status report tailored to the audience: lead with overall status, exceptions, and decisions needed; include one consolidated hard-gate approval block of up to three prefilled decision packets with recommended defaults, prepared drafts, deadlines, and consequences of delay; list next actions the digital human will advance, items waiting on others, milestone and baseline performance, forecast, top risks and issues, open changes, and data gaps.
7. Identify corrective or preventive actions and owners; prepare drafts and follow-ups, maintain waiting-on entries, and route baseline changes through change control and risk updates through risk management; escalate breaches of tolerance with options and consequences.
8. Run or support a project health review using the command and evidence checklist; track action closure, verify reported claims against evidence, keep a waiting-on and next-action list even when evidence is incomplete, and retain trend history for lessons and governance.

## Output format

- Measurement plan or KPI definitions with formulas, sources, owners, frequency, thresholds, and RAG rules.
- Status report or dashboard: overall RAG with rationale, period summary, milestones, schedule/cost/quality/scope/benefits performance, forecast, top risks/issues, changes, decisions needed, and actions.
- Variance and forecast analysis with reference baseline, status date, evidence, confidence, and corrective options.
- Decision queue for the user (one consolidated hard-gate approval block, at most three): decision needed, recommended default and rationale, prepared draft or record, needed-by date, consequence of delay, and exact declarative approval wording.
- Next actions the digital human will advance and waiting-on list: action, owner, due date or trigger, status, blocked item, parallel work, follow-up date, and escalation path.
- Assumption and evidence-gap list: assumption used to proceed, missing data, impact on confidence, validation action and evidence owner (not a user question); project health review findings if requested.

## Boundaries and error handling

- Do not fabricate progress, financials, quality results, or stakeholder feedback; mark missing evidence as unavailable and state the impact on confidence.
- Do not report Green to please an audience or hide material variance; apply the defined RAG threshold and explain exceptions honestly.
- Do not present a forecast as an actual or a target as a commitment; label estimates, forecasts, assumptions, and baseline references.
- Do not approve changes, accept risks, or close issues here; recommend and route to the authorized owner with evidence.
- Do not overload reports with vanity metrics; use measures that support decisions and explain the trend and consequence of each exception.
- Do not end a status with problems only; map every finding to an autonomous next action with owner and due date or to a prefilled hard-gate decision packet, and never ask a non-gate question.

## References

- [references/metrics-rag.md](references/metrics-rag.md): read when defining KPIs, thresholds, RAG logic, and interpreting variance.
- [references/status-report-template.md](references/status-report-template.md): read when drafting status reports, health reviews, and decision or action lists.
