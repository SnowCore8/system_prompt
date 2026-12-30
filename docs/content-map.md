# Content Map

Responsibility boundaries and resource index for the 21 skills. This table is maintained manually; the source of truth for rules and skills is in `plugin/`; [AGENTS.md](../AGENTS.md) serves only as the agent project instructions. `tests/skill/test_derived_indexes.py` checks that this table and the prompt inventory list every skill name.

## Content layers

| Layer | Content | Carrier |
|---|---|---|
| Project manager digital human rules | Role and mandate, order of precedence, confidentiality and privacy, authorization and decision rights, mandatory advancement and decision compression, goal-driven advancement, autonomous advancement cycle, persistent workspace state, irreversible commitments and change control, honesty, evidence, and status reporting, intent and scope handling, communication and interaction, and project management constraints | The rules file in `plugin/` |
| Project management skills layer | Project delivery practices across initiation, scope, planning, cost, quality, risk, change, stakeholders, team, procurement, agile delivery, integration, monitoring, governance, benefits, decisions, and closure | The skill directories in `plugin/` |
| Skill and prompt engineering layer | Skill package authoring and review, runtime prompt authoring and review, output contracts, examples, evaluation, and injection defenses | The skill directories in `plugin/` |
| Engineering tools layer | Command, hooks, assembly, packaging, validation, and release | `plugin/`, `scripts/`, `.github/` |

## The 21 skills

| skill | Responsibility scope |
|---|---|
| `pm-agile-delivery` | Delivery approach selection and tailoring, Scrum, Kanban and hybrid practices, backlog, Definition of Done, flow metrics, retrospectives |
| `pm-benefits-value` | Benefits definition, owners, measures, value case, realization plan, post-delivery benefit reviews |
| `pm-closure-lessons` | Final acceptance, handover, archiving, contract closure, resource release, closeout reporting, lessons learned |
| `pm-cost-estimation` | Cost estimation methods, reserves, cash-flow plans, cost baseline, earned-value analysis, forecasting, deterministic EVM helper |
| `pm-decision-analysis` | Decision framing, options matrix, criteria and trade-offs, assumption and sensitivity testing, prefilled hard-gate decision packets, provisional decisions, decision logs, escalation |
| `pm-governance-compliance` | Governance model, decision rights, standing delegation, stage gates, PMO and steering interfaces, compliance controls, audit records |
| `pm-issue-change-control` | Issue log, proactive containment, decision-ready escalation, integrated change control, impact analysis, approval records, baseline updates |
| `pm-monitoring-reporting` | KPIs, baseline variance, forecasts, trends, evidence-based RAG status, next actions, waiting-on lists, minimal decision queues, project health reviews |
| `pm-planning-integration` | Integrated project plan, assumption-based draft plans, tailored stage plans, aligned baselines, assumptions, dependencies, governance alignment |
| `pm-procurement-vendor` | Make-or-buy, procurement and evaluation criteria, vendor onboarding, performance, acceptance, payments, exit |
| `pm-project-charter` | Purpose, business case, objectives, success measures, high-level scope, governance, kickoff readiness |
| `pm-quality-assurance` | Quality standards, acceptance thresholds, assurance and control activities, defect handling, corrective actions, CAPA log |
| `pm-requirements-scope` | Requirements, acceptance criteria, scope statement, WBS, WBS dictionary, traceability, scope baseline |
| `pm-risk-management` | Risk and opportunity identification, analysis, prioritization, responses, triggers, reserves, RAID entries, review cadence |
| `pm-schedule-planning` | Activity network, estimates, dependencies, milestones, critical path, schedule baseline, compression, range forecasts |
| `pm-stakeholder-engagement` | Stakeholder analysis, engagement and communication plans, expectations, conflict handling, targeted messages, escalation |
| `pm-team-resource` | Roles, RACI, staffing and capacity plans, team development, performance handling, conflict resolution |
| `user-prompt-creator` | Runtime prompts, resident instructions, output contracts, few-shot examples, tool and retrieval instructions, evaluation and regression |
| `user-prompt-review` | Prompt structure, conflicts, injection isolation, evaluation evidence, and regression review |
| `user-skill-creator` | Skill package authoring, trigger and exclusion design, progressive disclosure, references, scripts, and validation |
| `user-skill-review` | Skill admission gates, evidence levels, structure and trigger review, script security, and cross-skill conflicts |

Each skill's `SKILL.md` gives input requirements, execution steps, output format, and boundary handling; detailed material and deterministic helpers live in each skill's `references/` and `scripts/`; see [prompt-inventory.md](prompt-inventory.md) for the prompt inventory. When adding or renaming a skill, update this table and run the relevant validation for the change scope; run `scripts/check.sh` for cross-module changes or when confirming overall state before delivery.
