# Glossary

This table defines the terminology used consistently across this suite; each skill's terminology standard follows this table, and the rules, skills, documents, commit messages, and review conclusions use the same terms.

| Term | Definition |
|---|---|
| Global Agent Behavior Constraints | The rules file inside `plugin/`: the constraints an agent must follow in every request |
| Rule domains | The seven themes of the Global Agent Behavior Constraints: confidentiality and privacy, authorization, irreversible operations, honesty and reporting, intent handling, expression and interaction, general coding constraints |
| Coding constraints | The code, interface, data, test, build artifact, documentation, and skill engineering rules governed by the 17 skills |
| Evidence | Reviewable test output, build logs, static checks, scan results, diffs, or review conclusions |
| Verification | Running the project's configured builds, tests, static checks, or scans per the change scope, keeping commands and exit codes; checks not applicable to this change state the reason and are marked not run |
| skill | A skill directory inside `plugin/`: `SKILL.md` plus the on-demand `references/`, `scripts/`, and `assets/` |
| MCP | Model Context Protocol; the protocol for connecting external tools and resources; engineering rules are in the `user-mcp-engineering` skill |
| hook | An injection script the host runs on session events; it fails silently and does not block the session |
| Source of truth | The single authoritative source file; both ends' entries and the release packages are assembled from the source of truth by scripts |
| Default style | Personal habits or preferences the user has not explicitly expressed in the request; does not constitute a constraint |

New concepts update this table before being referenced; when modifying rule or skill terminology, check this table and the terminology standard in sync, avoiding synonym duplication or homonym ambiguity.
