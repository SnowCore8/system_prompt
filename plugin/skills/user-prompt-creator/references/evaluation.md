# Evaluation Sets and Regression

This file defines evaluation-set freezing, metric selection, single-variable tuning, regression handling, and versioning requirements, avoiding proving improvement with a single sample, missing cost and latency baselines, or being unable to attribute after degradation. After completion, confirm tuning has a frozen baseline and every conclusion carries accuracy, cost, and latency metrics with reproducible samples.

## Evaluation sets and metrics

- Freezing comes first: the dataset, assertions, metrics, and cost baseline are fixed and a baseline score is run before tuning is allowed; the pre-tuning baseline score is the only comparison.
- Use cases cover normal, boundary, failure, and injection samples; favorable samples must be reproducible within the evaluation set, otherwise they do not count toward the conclusion.
- Metrics include at least accuracy, cost, and latency; reporting only accuracy masks cost and speed degradation.
- The evaluation-set path, model name, and budget are written as parameters or configuration (such as `<eval-set>`, `<model>`, `<budget>`; when unconfigured, use the project's existing evaluation set and current model, record the budget by measured cost, and mark unverified and record the gap when the evaluation set or budget is missing); rerun the baseline when they change.

| Approach | Example | Reason |
|---|---|---|
| Good | "Baseline: accuracy 82%, p95 latency 1.8s, cost 0.03 CNY per call; compare all three in one table after the prompt change." | The baseline is reproducible and can find cost and latency degradation |
| Bad | "The new prompt's output improved on one sample." | A single sample is not reproducible, and missing cost and latency easily masks degradation |

## Regression and versioning

- Change one variable at a time: changing the prompt, swapping the model, and changing the temperature are done separately, for attribution.
- Changing the model, temperature, or tool set is a behavior change and must rerun the evaluation.
- Version-control objects: the prompt, evaluation set, and evaluation results live in the same repository; production changes and evaluation results are committed in the same batch.
- Degradation handling: preserve the degradation samples and comparison metrics first, locate which change caused the degradation, then fix; when production is already affected, preserve the scene and evidence first, and rollback obtains the user's explicit consent per the critical decision point; only the emergency exception may minimize loss first and report immediately; after rollback, attribution and a fix plan must still be given.
- When samples are insufficient or the environment is unreproducible, mark unverified and the minimal reproduction conditions needed; do not replace evaluation conclusions with speculation.

## Boundary cases

- When the environment or data is insufficient to reproduce the evaluation, freeze the existing samples first, mark the gap and supplement conditions, and do not claim improvement.
