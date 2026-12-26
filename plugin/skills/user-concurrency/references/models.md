# Async and Concurrency Models

This file defines the applicable boundaries of each model and the execution-flow state recording requirements, avoiding blocking calls entering an event loop or unclear model boundaries. After completion, confirm there are no blocking operations inside the event loop and that each callback's thread and accessible state are answerable.

The model decides what is scheduled when and where blocking occurs; a wrong model choice spreads blocking to places that should not block, or leaves shared state without a clear boundary.

## Rules

- A thread is a preemptively scheduled execution flow sharing the same process memory; suited to CPU-bound tasks and independent blocking tasks; the thread count must be capped by the number of parallelizable resources; **do not create them without bound**.
- Coroutines and async/await are cooperatively scheduled, yielding at explicit wait points; suited to large amounts of I/O-bound, low-latency tasks.
- The event loop is a single-threaded scheduler that queues callbacks and async tasks; **it must not be blocked**: synchronous blocking I/O, long computation, and slow operations holding locks must not enter the event loop.
- A thread pool isolates blocking tasks from CPU tasks: blocking I/O and long computation must go to worker threads, and the event loop only does scheduling and fast paths; the pool size matches the task type, and a queue cap and rejection policy must be set.
- There must be an explicit boundary between models: cross-thread sharing uses locks or message passing; coroutines alternating within the same thread via await produce no data races, but shared state may still be interleaved between await points and must be handled with invariants and single atomic updates.
- Record which state each execution flow can access: "which thread does this callback run on, and what can it access" must be answerable.

## Judgments and boundaries

- Concurrency is structure (tasks split into execution flows that can advance independently; a single core achieves it through interleaving), parallelism is execution (multiple tasks truly running at once, requiring multiple cores); a single core can achieve concurrency but not parallelism.
- The reason for introducing concurrency must be decidable: responsiveness, throughput, or resource utilization, at least one of the three; without them, **do not introduce concurrency**.
- Benefits are based on measurements on the target hardware, not intuition; locking, switching, and memory synchronization all have costs.
- Concurrency does not solve a single-threaded algorithm's inefficiency: optimize the algorithm and data structure first, then consider concurrency.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | I/O-bound work uses async/coroutines | Wait points are at I/O boundaries and occupy no threads |
| Bad | Synchronous blocking I/O inside the event loop | One call stalls all tasks |
| Bad | Running long CPU computation in coroutines | No preemption between cooperative yield points |
| Good | CPU-bound work sizes the thread pool by core count | Threads do not exceed parallelizable resources |
| Bad | Creating threads without bound | Context switching and memory exhaustion |
| Bad | Not recording which thread a callback runs on | Shared state cannot be audited |

## Boundary cases

- When it cannot be determined which thread a callback runs on or which state it can access, mark assumptions per the event loop rules and verify; do not default to assuming single-threaded and race-free.
- When there is no measured concurrency benefit on the target hardware, do not introduce concurrency by intuition alone; mark it pending measurement.
- When the language runtime's scheduling model does not match the classification above, the runtime's official documentation prevails and the difference is recorded.
