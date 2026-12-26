# Measurement and Profiling

This file defines the reproducible conditions of benchmarks, hotspot location, and result reporting, avoiding optimization without a reproducible benchmark, guessing hotspots by reading code, and treating measurement noise as real benefit. After completion, confirm every optimization has same-definition before/after numbers, sample size, and fluctuation notes, and corresponds to a hotspot from profiling output.

## Benchmarks and profiling

- Establish the benchmark before implementing optimization: a benchmark is a set of repeatedly measured metrics (latency, throughput, memory) under fixed inputs, and must be reproducible: same script, same inputs, same environment, same definitions.
- Hotspots must be located with profiling: use perf, pprof, or an equivalent tool with sampling or instrumentation to locate where time, allocations, or locks mainly go; **do not guess hotspots by reading code**.
- The benchmark and profiling scripts and their committable input generation must be committed with the code.
- When the input set or results cannot be committed due to size, confidentiality, or environment differences, record acquisition and reproduction conditions and keep the result location, so the next optimization can reproduce the comparison.
- Measurement error and real differences must be distinguished: run results repeatedly and report the sample size and fluctuation (such as the minimum and median of multiple runs); when the difference is smaller than the noise, the conclusion must be "no significant difference"; **do not call it a benefit**.
- Production measurement is pragmatic and development measurement is reproducible: development-phase microbenchmarks are used to locate hotspots and re-measure local changes.

## Judgment and boundaries

- The optimization target must be a real hotspot appearing in profiling results, not a function that "looks slow"; boundary scenarios may substitute code-path and complexity evidence for profiling.
- The same benchmark set must be used for before/after comparison; once the environment, inputs, or definitions change, the numbers are no longer comparable, and the conclusion must be unverified and needing re-measurement; **do not claim benefit from new-environment numbers**.
- Boundary-scenario exception: paths with rare trigger conditions, unreproducible environments, or unstable sampling may be implemented without a benchmark, but the unmeasurable reason, substitute evidence (complexity, path counting, or deterministic reasoning), and the "unverified benefit" conclusion must be recorded; supplement the benchmark once the conditions allow.
- Tool division of labor: microbenchmarks measure local metrics, sampling profiling finds hotspots, instrumentation profiling supplements counts and call graphs, and load testing confirms system-level targets.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | Profiling locates 80% of time spent in one query; the benchmark runs 20 times and reports the median and fluctuation | There is hotspot evidence and noise is distinguished |
| Good | The benchmark script and committable results are committed with the code | Others can reproduce or review the conclusion |
| Bad | Rewriting a presumably slow sort on subjective judgment, concluding from a single run's duration | No hotspot evidence; a single value is drowned in noise |

## Boundary cases

- When the target environment cannot be sampled stably or profiling tools are unavailable, record the environment and tool limitations, switch to substitute evidence such as code paths, complexity, or deterministic reasoning, and mark "unverified benefit"; **do not fabricate measurement numbers**; supplement the benchmark once the conditions allow.
