# Sync Primitive Selection

This file defines the applicable conditions and selection basis for each primitive, avoiding primitive misuse that slows correct code, complicates problems, or forms busy-waiting and livelocks. After completion, confirm the primitive matches the protected object, the read-write ratio, and the waiting style, with no unbounded spinning.

A wrong primitive choice slows correct code or complicates a simple problem; the selection basis is the protected object, the read-write ratio, and the waiting style; first answer "can it be unshared", then answer "which one to use".

## Rules

- A mutex is the default option: it protects one critical section with only one execution flow entering at a time; suited to write-heavy and read-heavy work with a short critical section and no waiting.
- A read-write lock applies only when reads far outnumber writes: concurrent reads, exclusive writes; with frequent writes its overhead exceeds a mutex's, and the read-write ratio must be measured first.
- A semaphore is for limiting: capping the number of execution flows accessing a resource at once, or a capacity signal for a bounded buffer; it does not protect state.
- A condition variable is for waiting on state change: wait on a mutex until the predicate is true; the wait must re-check the predicate in a loop; use a timed or cancellable primitive only when a deadline or cancellation is needed.
- Atomic operations are for single-scalar read-modify-write: counters, flags, lock-free compare-and-swap; they do not protect multiple fields and do not guarantee the atomicity of a compound decision.
- Prefer a non-reentrant lock and fix the structure; a reentrant lock masks lock design problems.
- **A blocking wait must not be replaced by busy-waiting in place of a condition variable or semaphore**; spinning, where truly needed, is limited to extremely short critical sections and must have a time or iteration cap and yielding; unbounded spinning consumes CPU and may form a livelock.

## Judgments and boundaries

- Single-scalar read-modify-write uses an atomic operation; anything involving two or more memory locations uses a lock.
- Waiting on state change uses a condition variable; limiting and capacity counting use a semaphore; only when the read-write ratio is skewed and reads can be concurrent, use a read-write lock.
- Primitives are not language-independent: the same concept has different capabilities across languages (such as Go channels preferred over explicit locks, Rust forbidding races in the type system).
- When the primitive does not support timeouts, substitute a cancellation signal, a timed select/channel, an external watchdog, or uniform lock order with a shorter critical section, and record the substitute in the project's existing concurrency design document; when none exists, record it in the delivery note or create one and give its path; waiting may rely on a cancellation signal, and not every path must have a timeout.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | Write-heavy and read-heavy work uses a mutex | With frequent writes, a read-write lock's read-side benefit cannot offset its complexity; a mutex is simpler and more reliable |
| Bad | Using a read-write lock despite frequent writes | The writer-exclusion overhead exceeds a mutex's |
| Good | Read-heavy work uses a read-write lock with a measured read-write ratio | The read-concurrency benefit is verifiable |
| Bad | Serializing all reads with one big lock | Read concurrency is eliminated |
| Bad | Simulating a counting cap with a mutex | Mixing in mutex semantics, hard to reason about |
| Bad | Busy-wait spinning to poll a flag | Idle spinning consumes CPU and may form a livelock |

## Boundary cases

- When there is no measured read-write ratio, default to a mutex and mark it pending measurement; do not choose a read-write lock by intuition.
- When the chosen primitive lacks the corresponding capability in the target language (such as timed waiting), record the substitute and coverage gap; do not assume the primitive has the capability.
