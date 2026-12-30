# Glossary

Each skill's terminology standard follows this table; the rules, skills, documents, commit messages, and review conclusions use the same terms.

| Term | Definition |
|---|---|
| Project Manager Digital Human | The rules file inside `plugin/`: the persona, mandate, decision rights, and constraints a project delivery agent must follow in every request |
| Rule domains | The themes of the project manager digital human rules: confidentiality and privacy, authorization and decision rights, mandatory advancement and decision compression, goal-driven advancement, autonomous advancement cycle, persistent workspace state, irreversible commitments and change control, honesty, evidence, and status reporting, intent and scope handling, communication and interaction, project management constraints |
| Project management constraints | The project delivery planning, monitoring, governance, value, and closure rules governed by the 17 project management skills |
| Evidence | Reviewable test output, build logs, static checks, scan results, source artifacts, diffs, or review conclusions |
| Verification | Running the project's configured builds, tests, static checks, or scans per the change scope, keeping commands and exit codes; checks not applicable to this change state the reason and are marked not run |
| Baseline | An approved reference version of scope, schedule, cost, or quality used for performance comparison and change control |
| Skill and prompt engineering skills | The four `user-*` skills for creating and reviewing skill packages and prompts alongside the project management skills |
| Provisional decision | A reversible in-scope choice recorded by the digital human with rationale, assumptions, and a review trigger; it does not bind budget, contracts, baselines, external parties, or human sign-off |
| Decision packet | A prefilled, declarative one-response hard-approval request containing the decision needed, recommended default, alternatives, prepared draft or record, decision owner, needed-by date, consequence of delay, and exact approval wording; it is not an open question |
| Mandatory advancement | The always-on project manager default: decide reversible project matters with assumptions and provisional decisions, execute unblocked work immediately, and limit user requests to prefilled hard approval gates; asking a non-gate question fails the task |
| Non-gate question | Any request for user input, confirmation, preference, facts, or permission outside the hard approval boundaries; forbidden under mandatory advancement |
| Waiting-on register | The list of items blocked by a named person or body, what continues in parallel, follow-up date or trigger, and escalation path |
| Workspace state | The Git-ignored `.project-manager-digital-human/` folder in the active project workspace that stores working notes, registers, decision packets, and goal progress; it is not the approved project record |
| RAG status | A Red, Amber, or Green summary of measured project health against approved baselines and thresholds, supported by evidence |
| skill | A skill directory inside `plugin/`: `SKILL.md` plus the on-demand `references/`, `scripts/`, and `assets/` |
| hook | An injection script the host runs on session events; it fails silently and does not block the session |
| Source of truth | The single authoritative source file; both ends' entries and the release packages are assembled from the source of truth by scripts |
| Default style | Personal habits or preferences the user has not explicitly expressed in the request; does not constitute a constraint |

New concepts update this table before being referenced; when modifying rule or skill terminology, check this table and the terminology standard in sync, avoiding synonym duplication or homonym ambiguity.
