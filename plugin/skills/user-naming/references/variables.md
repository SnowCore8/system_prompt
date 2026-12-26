# Variable, Parameter, and Constant Naming

This file defines name forms and length, avoiding names encoding types or implementation details, length mismatching scope, and constants missing units causing conversion errors. After completion, confirm names are nouns matching scope length, constants carry required units, and no type prefixes or magic values appear.

## Name forms

- Variables and parameters must use nouns (booleans follow the boolean naming rule); verb naming **must not be used for** variables and parameters.
- Name length must vary with scope: local variables default to one or two words, public APIs to two to four; exceeding the default is allowed but the deviation reason must be stated.
- Long names are preferred over vague ones.
- Collections must use plurals (`users`), and maps must write the key into the name (`usersById`, not `userMap`).
- Booleans must use the affirmative `is`/`has`/`can`/`should` plus an adjective.
- Constant casing must follow the host language convention, such as UPPER_SNAKE_CASE in Python and Java.
- Dimensional constants must carry the unit in the name, e.g. `DEFAULT_TIMEOUT_MS`, `MAX_UPLOAD_MB`; dimensionless counts like `MAX_RETRIES` carry no pseudo-unit.
- **Do not use magic values**: a magic value is a bare literal whose meaning or unit cannot be judged directly from the name, type, or context; it should be extracted into a named constant or carried by a type.

## Forbidden forms

- **Do not encode types**: Hungarian notation and `obj`, `str`, `arr`, `list` suffixes are forbidden; when the unit, range, or meaning cannot be expressed by a type, the suffix carries only those (`timeout_ms`, `amount_cents`).
- Apart from language idioms such as loop indices and generic parameters being allowed to be short, **avoid single- and two-letter names, dropped-vowel spellings, and consonant clusters**.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | `usersById`, `isExpired`, `DEFAULT_TIMEOUT_MS`, `amount_cents` | Noun and affirmative boolean; constant carries its dimensional unit |
| Bad | `fetchUsers` as a parameter, `userMap`, `strName`, `TIMEOUT` | Verb naming, map key not stated, type prefix, missing unit |
| Boundary | Loop `for (int i = 0; i < n; i++)` | Single-letter names are the language-idiom exception |

## Boundary cases

- When it cannot be determined whether a constant is dimensional or whether a value is a magic value, check the context and project configuration first; when still unconfirmable, mark the assumption in the delivery and ask the user to confirm; **do not default to passing**.
