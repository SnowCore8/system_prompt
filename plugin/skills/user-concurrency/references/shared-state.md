# Shared State and Data Races

This file defines the judgment conditions and synchronization requirements for data races, covering three root causes — atomicity, visibility, and lock granularity — avoiding substituting sleep or luck for synchronization and letting execution flows read intermediate state. After completion, confirm every shared read or write has a synchronization basis and every detector report has been handled item by item.

A data race is decidable: two or more execution flows concurrently accessing the same memory location, at least one of them writing, with no synchronization establishing a happens-before relationship; this section handles the three root causes of races — atomicity, visibility, and lock granularity.

## Rules

- Synchronization must establish a happens-before relationship; **do not substitute sleep or luck for synchronization**.
- Single-scalar read-modify-write (such as a single-field `count++`) must use an atomic type, not a lock; anything involving two or more fields or a check-then-act read-modify-write must hold a lock, with both the read and write sides holding the same lock.
- What a lock locks is an invariant, not fields: one lock must protect a group of fields that hold together, and any path reading or writing only part of them must hold the same lock.
- Visibility must be established by locks, atomic operations, or memory barriers; **not by the passage of time**; Java's `volatile` only guarantees visibility and ordering, and C/C++ `volatile` provides no inter-thread synchronization semantics.
- Complex invariants are preferably resolved with message passing or immutable values, not by adding more locks.
- Locking only the write side and not the read side still lets the reader see the half-written intermediate state; **both the read and write sides must be protected at the same time**.

## Judgments and boundaries

- Judging a data race needs only three conditions: multiple execution flows accessing the same location, at least one writing, and no happens-before relationship; all three at once constitutes a race.
- Atomicity protects only a single operation; when two or more fields jointly form an invariant, protecting them separately with atomic types can still be broken concurrently.
- The consequence of a race is any value the memory model permits: a crash, an intermediate state, or a wrong result reproduced only under specific scheduling.
- Deadlocks and inconsistent lock order do not present as data races; they belong to `references/deadlock.md`.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | Reads and writes hold the same lock | Both sides are protected by the same synchronization |
| Bad | Locking only the write side, leaving reads unlocked | The read side sees the half-written intermediate state |
| Good | One lock protects the whole invariant | The compound invariant is protected as a whole |
| Bad | One atomic type per field | The compound invariant can still be broken concurrently |
| Bad | Sleeping to wait for another thread's write | Visibility is not guaranteed by the passage of time |
| Boundary | Splitting locks by data rather than by method | Fields with consistent semantics must be protected by the same lock |

## Boundary cases

- When it cannot be confirmed whether a concurrent access has a happens-before relationship, treat it as unsynchronized and complete the lock or atomic operation; do not assume synchronization exists.
- When access paths or the read-write ratio are incomplete, first list all paths with the detector and code review, mark the unverified parts; do not conclude single-execution-flow access by guesswork.
