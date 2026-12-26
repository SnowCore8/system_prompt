# Documentation: Tutorials and How-To Guides

This file defines the positioning and writing differences among the four page types, avoiding readers confusing page types, steps not being self-checkable, or looking for operating steps in explanation pages. After completion, confirm every page's type is clear, steps can be independently verified, and generatable reference content keeps no handwritten copy.

## Tutorials

- Page types follow Diátaxis's four types: tutorial, how-to guide, reference, and explanation; a tutorial faces the learner completing one example step by step, and a how-to guide faces the practitioner reaching a goal quickly.
- A tutorial must state the expected result and prerequisites at the start, followed by numbered steps, ending with the final result and next steps.
- Every tutorial step must be independently verifiable: the reader can judge whether they did it right; the step order is the reader's execution order.
- Tutorials only teach supported paths; variants and alternatives must go into guides or reference without interrupting the main line.

## How-to guides

- Each guide answers only one task, and must completely state the goal, prerequisites, steps, verification, and common failures — five items.
- The guide must put the supported path first and mark it; other options are listed later with trade-offs noted.
- Every command must state the working directory and variables, and be directly runnable after copying; **screenshots must not replace commands**.

## Reference and explanation

- Reference pages must list options, default values, and constraints exhaustively and precisely.
- Versioned, cross-platform, or audience-split reference pages must state the applicable version, platform, and audience.
- Generatable reference pages must be generated from source data; **do not handwrite generatable reference pages**.
- Explanation pages answer "why it works this way" and carry the model and trade-offs; when the reader only needs an answer, do not lead them to an explanation page.

| Approach | Example | Reason |
|---|---|---|
| Good | The tutorial opens: "after completion, `out.json` appears under `<workspace>/demo`; prerequisites are Node.js 22 and a read-only token", each step with a check command | Readers can self-check step by step and know when it is done |
| Bad | The tutorial opens by listing three alternative architectures, with "you could also use Y" interspersed in the main steps | Variants interrupt the main line and the learner does not know which path to follow |
| Boundary | The reference page generates its parameter table from `schema.json`; the page top only states the generation command | Generatable content is not handwritten, avoiding drift from source data |

## Boundary cases

- When the page's Diátaxis type or the reader task is unclear, confirm with the user or mark the assumption first; do not write a tutorial as a reference list.
- When supported versions, platforms, or generation sources cannot be confirmed, mark "unverified" and state the information to be supplemented; do not fabricate version numbers.
