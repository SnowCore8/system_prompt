# Tool Naming, Description, and Parameters

This file defines the contract requirements for tool naming, description, and parameter schema, avoiding the model choosing the wrong tool because of vague descriptions or redundant parameters, or schema-implementation drift causing call failures. After completion, confirm tool names, descriptions, schema, and implementation match item by item.

## Naming and description

- **Tool names must be lowercase and carry the namespace with dots or underscores**, for example `repo.list_branches` or `repo_list_branches`.
- Within the same server, unify on one grouping separator; group names express the domain, verbs express the action.
- The tool description must state the trigger conditions, including when to use it and when not to, and give an input/output summary; a description that only lists features cannot help the model choose.
- The tool description must match behavior: when renaming, changing parameters, or changing semantics, update the description in sync; **otherwise the model will call the old contract**.

## Parameter schema

- Every tool's schema must declare types, required fields, defaults, enums, and format constraints with JSON Schema 2020-12; the schema is the contract, not a comment.
- Required parameters keep only information the caller must provide.
- Values the server can derive (current user, working directory) must not be parameters; redundant parameters increase the call failure rate.
- Parameter names and descriptions must use stable vocabulary from the caller's language, and enum values must be written as predictable constants.
- Compatible evolution: adding an optional parameter is a compatible change; removing a parameter, changing required, or narrowing an enum is a breaking change, handled per the global "No backward compatibility by default" rule.
- Only when the user explicitly requires compatibility with old clients, follow the global rule with a version and deprecation window.

| Approach | Example | Reason |
|---|---|---|
| Good | `invoice.search`, description states "search invoices by number or status; use `invoice.create` to create one", enum `status` takes `draft`, `paid` | The name expresses domain and action; trigger conditions and boundaries are judgeable |
| Bad | `search2`, description only says "search", parameter `status` is a free string | The model does not know when to use it; unpredictable enums make wrong values easy |
| Boundary | The client requires old-version compatibility; before removing `legacy_flag`, mark it deprecated and state the removal date | Provide a deprecation window only when the user explicitly requires compatibility |

## Boundary cases

- When the tool caller's language, domain naming, or derivable values cannot be confirmed, confirm with the user or mark the assumption first; **do not add redundant parameters on your own**.
- When it is unclear which side — schema or implementation behavior — needs to change, check the caller and tests first and mark the assumption; do not unilaterally change the contract before confirmation.
