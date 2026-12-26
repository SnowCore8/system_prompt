# Deadlocks and Livelocks

This file defines the identification, investigation, and cycle-breaking methods, covering lock order, timeouts, and priority inversion, avoiding circular waits or infinite retries stalling execution flows without locating a cycle-breaking point. After completion, confirm the investigation record contains a resource wait graph or watchdog output and that multi-lock paths are order-auditable.

A deadlock is the four conditions of mutual exclusion, hold and wait, no preemption, and circular wait holding at once; breaking any one of them eliminates it; a livelock is execution flows still active, oscillating between yielding and retrying while no flow makes progress; both present as stalls, but the investigation and repair methods differ.

## Rules

- A partial order must be determined for the global lock set, and every execution flow acquires locks in that same order.
- Two code blocks acquiring the same lock group in opposite orders constitute a circular wait; together with the other deadlock conditions it forms a deadlock.
- When a uniform lock order cannot be guaranteed or finite waiting is needed, adopt timeout-carrying try-locks from the second lock onward where the primitive supports it; on failure release the held locks and retry, or report a timeout.
- When the primitive does not support timeouts, eliminate cycle waits through uniform order and reduced lock nesting; shrinking the hold interval only narrows the race window and cannot replace cycle breaking; the path must be recorded.
- Paths using try-lock or timed waiting must record the lock count, timeout cap, and retry cap in the project's existing concurrency design document; when none exists, record it in the delivery note or create one and give its path; paths whose primitive does not support timeouts must record the substitute measure; otherwise the deadlock is only converted into infinite retry.
- While holding a lock do not acquire other locks with unknown order, do not call back, and do not perform I/O; lock nesting hands the order over to external code.
- Reduce the number and granularity of locks: one big lock produces no deadlock but eliminates concurrency; when splitting locks by invariant, the global order must be stipulated at the same time.
- A livelock must be repaired with yielding and retry caps: random backoff, asymmetric delays, or eventual failure reporting, guaranteeing that at least one side makes progress.
- Priority inversion: a high-priority execution flow waits for a lock held by a low-priority flow, which is preempted by a medium-priority flow; handle it with priority inheritance, priority ceiling, or a shorter critical section.

## Judgments and boundaries

- Investigation first draws the resource wait graph: execution flows as nodes, edges meaning "holds X and waits for Y"; a cycle means a deadlock, and any edge on the cycle is a cycle-breaking point.
- Cycle-breaking methods: uniform order (eliminates circular wait), try-lock with timeout (breaks hold and wait), fewer locks (merges invariants), moving callbacks and I/O out of the critical section (eliminates lock nesting).
- When the detector does not cover deadlocks, use a watchdog with timeouts to print each execution flow's lock state on a stall.
- Priority inversion is not a data race; the wait chain must be reproduced first, then repaired with priority inheritance, priority ceiling, or a shorter critical section.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | Globally consistent lock order `account` → `ledger` | Acquiring in a partial order forms no cycle |
| Bad | Two code blocks locking in opposite orders | Opposite orders constitute a circular wait |
| Good | Try-lock with timeout and release-then-retry | Finite waiting, no permanent stall |
| Bad | Waiting for the second lock forever | The deadlock becomes a permanent stall |
| Bad | Calling external code while holding a lock | Lock order is decided by external code |
| Good | Finding cycles with a resource wait graph | Any cycle-breaking point on the cycle is locatable |

## Boundary cases

- When the global lock order cannot be determined, first list the lock set and dependencies with a resource wait graph and mark the pending order; do not let a new path decide the order on its own.
- When the primitive does not support timeouts and no watchdog can be set, record the substitute measure and uncovered risk for that path.
