# Immutability and Message Passing

This file defines the selection order among immutable, ownership transfer, and locked sharing, avoiding sharing data wholesale to save a copy and forcing the system to rely on locks for correctness. After completion, confirm the shared-data rework has a recorded judgment and that after ownership transfer the creator no longer accesses it.

The most reliable concurrency correctness is having no shared mutable state; this file's default order is: immutable first, then message passing, and locked sharing last.

## Rules

- An immutable value produces no data race: it never changes after creation, and any execution flow reading it concurrently is safe; immutable data structures, frozen mutable objects, or defensive copies must be adopted.
- Message passing gives data exactly one owner: the data is mutable at the creator, ownership is transferred to the receiver via a channel or queue, and only one execution flow can access it at any moment.
- After transfer the creator must not read it again; ownership transfer must be enforced by the type system or convention.
- The channel or queue itself needs synchronization, but what is transferred is ownership, not sharing; between send and receive there is a synchronization boundary.
- Immutability is the default, locking is the exception: when no reason can be written for "why mutable state must be shared", rewrite with immutability or message passing first.
- Copying large objects has a cost, but it buys zero races; on hot paths prefer sharing the immutable part and copying only the mutable part.

## Judgments and boundaries

- Judgment order: data that can become an immutable value becomes one; otherwise check whether ownership can be transferred; locked sharing comes last.
- Trade-off criteria: copy cost is measurable, race risk has detector evidence; when the two are comparable or evidence is insufficient, choose immutable or message passing, not shared plus locked.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | Return an immutable value or a defensive copy | Callers and internals share no mutable state |
| Bad | Expose the internal mutable object directly | Callers and internals share it, bypassing synchronization |
| Good | Transfer ownership via a channel | Only one execution flow can access it at any moment |
| Bad | Both sides keep using it after transferring the reference | Ownership is unclear, still shared |
| Bad | Locking the same data everywhere | More locks, harder reasoning |
| Boundary | Share the immutable part, copy the mutable part | Avoids whole-data sharing risk for a smaller copy cost |

## Boundary cases

- When it cannot be determined whether an object is still read by the creator after transfer, treat it as shared state and complete the transfer constraints, or mark it unverified.
- When both copy cost and race evidence are missing, choose immutable or message passing rather than shared plus locked, and mark it pending measurement.
