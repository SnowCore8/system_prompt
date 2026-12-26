# Defect Reports and Reproduction

This file defines the four report elements and the trimming standard for the minimal reproduction, avoiding vague statements entering changes without reproduction. After completion, confirm the four report elements are complete and the reproduction steps are trimmed until deleting any single step stops triggering it.

A defect report is the process of turning a vague statement into decidable facts; an unreproduced defect cannot have its fix verified, nor can it prevent regression.

## Rules

- The report must contain four elements: minimal reproduction steps, environment (language and runtime versions, platform, dependencies and versions, configuration), expected result, and actual result.
- A report missing "expected vs actual" or the reproduction steps must first carry out an investigation and reproduction attempt that does not touch code or data using the available information, record the missing information, and continue completing the remaining executable tasks; a multi-point defect whose cause requires guessing must not have its code changed without a decidable reproduction.
- A deterministic, single-point, immediately verifiable defect (typo, boundary, null check) may be fixed directly with a regression test added, without waiting for a complete reproduction.
- When it cannot be reproduced, record "cannot reproduce" and list the environments and steps tried; do not guess, and continue completing the remaining executable tasks; a guessed change cannot be matched to the defect and cannot prove the fix.
- The minimal reproduction must reach the "minimal" standard: trim until deleting any single step stops triggering it; anything over ten steps or needing a full environment to execute must be split into multiple independently reproducible minimal defects, or the environment preparation steps must be listed separately with dependencies recorded.
- The environment must be complete enough to re-run, including the operating system, runtime version, locked dependency versions, configuration differences, and data scale; merely saying "no problem on my machine" does not constitute an environment description.

## Judgments and boundaries

- Criterion: the fix commit message can reference steps or a test that decidable-reproduce the defect; probabilistic or timing defects attach the trigger condition, scheduling or load condition, and failure record, attach the random seed when random input or random scheduling is involved; an unreferenceable one counts as unreproduced.
- Trimming the minimal reproduction: start from the complete scenario, delete unrelated inputs, dependencies, and data step by step, re-running after each deletion to confirm the defect still triggers.
- The minimal reproduction code or command must be attached; do not paste the entire service log; attached key data samples must be desensitized.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | The report has the four elements and the minimal reproduction | Decidable and reproducible |
| Bad | The report only says "sometimes fails" | Neither decidable nor reproducible |
| Bad | Submitting a "might be useful" change without reproduction | The change is a guess and cannot prove the fix |
| Good | Listing tried environments and steps when it cannot be reproduced | Later investigators can continue |
| Bad | Attaching the complete service log and full data | Later reviewers cannot audit it and data may leak |

## Boundary cases

- When the report lacks reproduction steps, the expected result, or environment information, record the missing items and investigate with the available information first; do not fabricate missing facts.
- When it cannot be reproduced, mark "cannot reproduce" and the reproduction information needed; do not guess the fix.
