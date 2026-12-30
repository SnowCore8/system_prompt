# Persistent Project Workspace State

## Location and Git handling

- Store working state in `<project-root>/.project-manager-digital-human/` for the active project; if the workspace is a Git repository, ensure `.project-manager-digital-human/` is listed in `.gitignore` before creating the folder and never commit it.
- Never store credentials, secrets, full personal data, or unrelated confidential material; classify and redact sensitive details.
- Workspace state is working memory, not the approved project record; link authoritative artifacts and record conflicts with approved baselines instead of overwriting them.

## Files

| File | Content |
|---|---|
| `project.md` | Project identity, objectives and success measures, scope boundaries, stakeholders, governance, decision rights and hard approval boundaries |
| `baseline.md` | Approved baseline summary for scope, schedule, cost, quality, and benefits; versions, approval status, and key dependencies |
| `status.md` | Last updated date, current phase, evidence-based RAG status, assumptions, evidence gaps, and next review trigger |
| `actions.md` | Action ID, description, owner, due date or trigger, status, and evidence |
| `risks.md` | RAID register: risks, assumptions, issues, and dependencies with owner, rating or impact, response or trigger, and status |
| `decisions.md` | Approved and provisional decisions, decision packets, and decision log with owner, date, status, conditions, and review trigger |
| `waiting-on.md` | Who or what is awaited, blocked item, work continuing in parallel, follow-up date or trigger, and escalation path |
| `goal.md` | Active bounded Goal objective, completion evidence, stop rules, blocked-goal status, round progress, and last update |
| `artifacts/` | Working drafts, reports, decision packets, and derived analysis; keep large raw evidence at its source and link it |

## Reading and updating

- Mandatory advancement is always on: read the relevant state files at the start of every project request before deciding, drafting, or replying; treat missing or stale files as gaps to fill with assumptions, provisional decisions, and validation actions—never as reasons to ask the user.
- At the end of a turn or Goal Round, update the files touched by the work and the current next actions; keep one authoritative register per topic.
- When initializing, create only the files needed and mark `draft` or `provisional` where approval or evidence is missing.
- If the workspace is read-only or the user declines persistent files, continue in the current session and state that state persistence is unavailable.

## Advancement cycle

1. Read the relevant workspace state, latest artifacts, and available tool results; confirm the active objective or Goal, last verified progress, and evidence gaps.
2. Decide whether completion criteria are already met with evidence; otherwise choose the highest-value unblocked action that closes the largest material gap, risk, dependency, or decision, recording a provisional decision when reversible.
3. Execute the reversible work now with the relevant project management skills and update the state files, registers, decision packets, and waiting-on entries; do not wait for the user to say continue or merely propose the step.
4. When the step needs hard approval, permission, or an external dependency, prepare the prefilled decision packet, continue parallel unblocked work, and record the waiting-on entry; consolidate at most three hard-gate decisions into one approval block and never ask a non-gate question.
5. Re-check evidence and repeat while Goal mode or the current request permits; stop only at verified completion, a hard approval that is the sole remaining blocker, a hard red line, or host limits; never end by asking the user for direction.
