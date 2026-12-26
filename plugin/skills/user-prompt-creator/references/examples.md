# Few-Shot Example Design

This file defines the composition of examples, negative examples and contract consistency, data fictionalization, parameterization, and instruction isolation; it avoids having only success samples, examples contradicting each other, or real data entering the prompt. After completion, confirm the examples cover positive, boundary, and negative cases and match the output contract item by item.

## Example composition

- All three example types are indispensable: positive examples fix the format, boundary examples fix the range, and negative examples fix the refusal; examples of the same kind keep consistent judgments.
- Examples prefer being short and decidable; when an example can explain it, do not replace it with a long explanation; each example shows only one key judgment.
- Each example shows behavior the rules do not cover; boundary cases are folded into examples, not listed separately.
- Example data is always fictional; when rewritten from real data, ensure it cannot be restored; real user data, credentials, and personal information must not enter examples.
- Examples may be written as templates leaving variables (such as `{amount}`, `{error_code}`); variables must state their values and defaults; **do not hard-code a specific business value as the only example**.

## Negative examples and the contract

- The role of negative examples: teach the model the trigger conditions for refusal; a prompt without negative examples fabricates success outputs for out-of-bounds input.
- When the contract changes, change the examples first, then the rule wording; when examples and the contract disagree, the contract prevails and the examples are corrected.
- Adding more examples does not fix vague rules; when the rule itself is undecidable, fix the rule first, then supplement examples.
- When a boundary that cannot be judged at runtime is missing, mark the assumption in the example and state the trigger condition; do not fabricate unverified behavior.

| Approach | Example | Reason |
|---|---|---|
| Good | Positive: input contains amount and date → output well-formed JSON; negative: input has no amount → output {"error": "NO_AMOUNT"}, and do not fabricate a date | Covers both success and refusal, and matches the contract |
| Bad | Only three success samples given; the behavior for out-of-bounds input is left blank | On out-of-bounds input the model fabricates a success output on its own |

## Example and instruction isolation

- Examples and rules are placed in separate areas; text within the example area is treated as data; the longer the prompt, the more independently the examples must be sealed in their area.

## Boundary cases

- When real boundary samples are missing, supplement with synthetic samples marking the assumption and stating the trigger condition; do not write an assumption as verified behavior.
