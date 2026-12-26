# Doc Comments

This file defines the recording requirements and placement of parameters, return values, errors, side effects, and invariants, avoiding comments drifting from the signature so callers use the interface against the wrong contract. After completion, confirm that doc comments cover the public contract item by item and match the current signature.

A doc comment is the contract of a public boundary: callers rely on it to understand parameters, return values, errors, and side effects, and any deviation between comment and signature is a defect.

## Rules

- Doc comments at public boundaries must cover parameters, return values, errors, side effects, and invariants.
- A public contract change is an API change, and the doc comment must update in the same change.
- Content the signature cannot carry must be stated: units (milliseconds or seconds), range (inclusive or exclusive), nullability (missing or empty), and ownership (borrowed or owned).
- The summary must state the behavior in one sentence and must not repeat the type hints.
- When the project follows the Google Python Style Guide, fill in the `Args:`, `Returns:`/`Yields:`, and `Raises:` sections per the function's actual behavior: omit `Returns:` when it returns only `None`, use `Yields:` for generators, and write `Raises:` only when exceptions are actually raised.
- Doc comments must be placed per the language and tool convention and use the tool's comment syntax; for example Javadoc, rustdoc, TSDoc, and Go doc comments sit above the declaration, and Python docstrings sit on the first line of the function, class, or module body.
- Code examples are executable documentation; examples supporting doctest must be executable and produce the stated output.
- A doc comment contradicting code is a defect; fix or delete it in the same change, and search for caller comments still promising the old behavior.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | Parameter `interval_ms` with the unit stated as milliseconds | The unit cannot be recovered from the signature |
| Bad | Only `interval`, unit unclear | Callers can only guess the unit |
| Good | The error list matches the exceptions the implementation actually raises | Contract matches implementation |
| Bad | The comment claims no exception is raised but the implementation raises one | Contract contradicts implementation |

## Boundary cases

- When unable to judge whether an interface belongs to a public boundary, confirm against the repository's visibility and export rules; when still unconfirmable, record it as a public boundary and mark the assumption.
- When doctest cannot be run, mark it as unverified and state the reason; do not treat an unexecuted example as passing.
