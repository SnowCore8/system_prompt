# Tool Directives

This file defines the syntax, scope, and cleanup requirements of tool directives, avoiding overly broad or outdated directives masking real violations and accumulating technical debt long-term. After completion, confirm that each suppression is limited to the smallest effective scope, carries a reason, and has an expiry or cleanup condition.

Tool directives are comments read by machines and must exactly match the tool's syntax and scope; a suppression is not a fix, and an outdated directive masks the signal the next time a real violation appears.

## Rules

- Tool directives must exactly match the tool's syntax and scope and be placed where the tool reads them.
- Tool directives must use the narrowest scope that works: one line first, then one function, then one file.
- Each tool directive must carry a reason, in the form the tool supports: `// eslint-disable-next-line no-console -- CLI output is the product.`
- A reason at one location must not be expanded into a repo-wide disable; when a repo-level suppression is truly needed it must state the reason and the expiry date, and when an owner mechanism exists record the owner.
- A suppression is not a fix: a file-level suppression must state when it can be removed, and when a ticket system exists leave a cleanup ticket.
- When the language supports it, prefer annotations or attributes over comments; global configuration items go into the configuration file, not as inline comment directives next to the call site.
- An outdated directive no longer suppressing anything is redundant content and must be deleted before it masks the next real violation.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | `// eslint-disable-next-line no-console -- CLI output is the product.` | Single-line suppression with a stated reason |
| Bad | Repo-wide disable of `no-console` | A reason at one location cannot exempt the whole repo |
| Good | A function-level suppression states when it can be removed, and links the ticket when one exists | Cleanup timing is decidable |
| Bad | A bare suppression with no reason | The suppression basis and removal timing cannot be judged |

## Boundary cases

- When unable to confirm whether a scope is the tool's minimum reading scope, first query the tool documentation or verify locally; do not expand the scope before it is marked unverified.
- When the expiry date or cleanup timing cannot be determined, mark it as pending confirmation and ask the user; do not leave an empty suppression condition.
