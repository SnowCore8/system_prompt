---
name: pm-planning-integration
description: Integrates scope, schedule, cost, quality, resource, risk, and communication plans into a tailored plan with aligned baselines and dependencies. Use when consolidating plans or preparing stage plans. Outputs integrated plan, assumptions, and baseline summary. Not used for individual plans.
---

# Integrated Planning and Tailoring

Unify specialist plans into a coherent, tailored project management plan with consistent baselines, assumptions, dependencies, and governance alignment. The approach aligns with PMBOK 7 planning performance domain, PRINCE2 7 plans theme and tailoring principle, and ISO 21500 integration and planning concepts.

## Input requirements

- Charter or business case, governance model, decision rights, tolerances, and required stage gates or reporting cadence.
- Outputs or drafts from scope, schedule, cost, quality, risk, resource, stakeholder, procurement, benefits, and governance planning.
- Assumption, constraint, dependency, and lessons-learned registers; organizational process assets and tailoring guidance.
- Known cross-plan conflicts, resource constraints, funding limits, contractual milestones, and approval statuses.
- Missing plans or conflicting data: record the gap, state assumptions and provisional decisions for a usable draft, and continue integrating available plans; convert hard approval gates into one consolidated prefilled decision packet and never ask a non-gate question.
- Existing persistent workspace state under `.project-manager-digital-human/` when present, distinguished from approved project artifacts.

## Execution steps

1. Determine the planning boundary, plan hierarchy, versioning convention, baseline set, and tailoring decisions; identify which specialist plans and governance artifacts are in scope.
2. Map integration points across scope, schedule, cost, quality, resources, risk, communications, procurement, benefits, and compliance; define owner, source artifact, version, and review cadence for each.
3. Reconcile plans for consistency: WBS to schedule and cost IDs, milestone and funding timing, quality activities in schedule and cost, risk responses resourced, resource capacity aligned to schedule, and benefits enabling deliverables in scope.
4. Analyze assumptions, constraints, and dependencies for validity, ownership, impact, and required-by dates; validate critical assumptions or convert them into risks, decisions, or actions.
5. Structure phase or stage plans and stage gates with entry criteria, key deliverables, exit criteria, required evidence, and approval authority; align cadence with predictive, agile, or hybrid delivery.
6. Conduct an integrated review: what-if and sensitivity checks, conflicts, trade-offs, and feasibility; resolve contradictions from available evidence and record provisional decisions for reversible choices, prepare one consolidated decision packet only for choices beyond tolerance, and continue all other integration work.
7. Define plan maintenance and configuration control: baseline approval, versioning, change control linkage, update cadence, and distribution; ensure plans are operable rather than prose-only.
8. Prepare the plan for approval or clearly label the draft; maintain waiting-on entries for missing plans and hard approvals while advancing all unblocked integration work; hand off baselines, measures, and dependency status to monitoring, reporting, and execution skills and record owner accountabilities and acceptance evidence in the plan.
9. Maintain the persistent workspace state under `.project-manager-digital-human/` per [references/workspace-state.md](references/workspace-state.md): ensure `.gitignore` excludes it, keep working notes linked to authoritative artifacts, and update the affected files after work.

## Output format

- Integrated project management plan with a table of contents or map of component plans, baseline versions, approval status, and tailoring record.
- Baseline summary: approved scope, key milestones, schedule range, cost baseline and reserves, quality thresholds, resource envelope, and benefits targets.
- Assumption, constraint, and dependency register with owner, validation, status, impact, and linked records.
- Phase or stage plan with gate criteria, and integration review notes listing conflicts, assumptions, provisional decisions, and follow-up actions.
- Waiting-on list and one consolidated hard-gate decision queue: missing plans or approvals, recommended default, prepared draft, follow-up date or trigger, and escalation path.

## Boundaries and error handling

- Do not recreate detailed specialist plans here; integrate their outputs, reference their IDs and versions, and send gaps back to the responsible skill or owner.
- Do not approve a baseline, tolerance, or scope change beyond delegated authority; record approval requirements and owners.
- Do not hide inconsistent plans under a narrative summary; list unresolved contradictions and their impact, and escalate before claiming a coherent baseline.
- Do not copy sensitive or irrelevant boilerplate into the plan; keep it usable, concise, and linked to operative artifacts.
- When component plans are missing or unapproved, still produce the integrated draft from available inputs with explicit assumptions and provisional decisions, mark missing decisions and baselines, and prepare a prefilled consolidated decision packet only for hard approvals; never ask a non-gate question and do not stop the whole plan.

## References

- [references/integrated-plan.md](references/integrated-plan.md): read when structuring or reviewing the integrated project management plan and tailoring record.
- [references/assumptions-dependencies.md](references/assumptions-dependencies.md): read when validating assumptions, tracking dependencies, and reconciling cross-plan conflicts.
- [references/workspace-state.md](references/workspace-state.md): read when initializing or updating the persistent `.project-manager-digital-human/` workspace state.
