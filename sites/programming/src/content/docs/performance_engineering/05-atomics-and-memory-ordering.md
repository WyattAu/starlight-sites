---
date: 2026-12-21T00:00:00+00:00
title: "Atomics and Memory Ordering: The Contract Beneath the Lock"
description: "Load, store, fetch-and-add, compare-and-swap -- the Relaxed to Acquire/Release to SeqCst ordering ladder, the store buffer intuition, ABA and its mitigations, when lock-free is worth it (rarely), and the file-system analogue: atomic write-then-rename commits."
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "Programming", "url": "https://programming.wyattau.com"}, {"name": "Performance Engineering", "url": "https://programming.wyattau.com/performance_engineering/"}, {"name": "Atomics and Memory Ordering", "url": "https://programming.wyattau.com/performance_engineering/atomics-and-memory-ordering/"}]
}
</script>

**The Defect.** Every [lock](/glossary/) you have ever taken is built from a handful of
atomic machine instructions, and so is every lock-free structure that
replaces one. The gap between those two worlds is memory *ordering*: cores
and compilers reorder memory operations freely as long as each [thread](/glossary/)'s own
view stays consistent, so a plain flag plus a payload is a data race even
when both operations are individually atomic. Ordering annotations are how
you tell the machine exactly how much reordering to forbid -- pay only for
the coordination you need, and get correctness instead of luck.

**The One-Line Reveal.** A store leaves your core before it reaches memory;
an ordering is a promise about when everyone else must have seen it -- and
the three rungs (Relaxed, Acquire/Release, SeqCst) are three price points
for that promise.

**History.** The x86 memory model (TSO, 1980s hardware, formally specified
in the 2000s) is "strong": loads are not reordered with loads and stores are
not reordered with stores, so x86 code gets away with sloppy ordering that
breaks on ARM. C++11 standardised the six-ordering vocabulary that Rust
inherited almost verbatim, after a decade of lock-free code that worked on
one vendor's silicon and silently corrupted data on another's. The formal
_models_ (Lamport's sequential consistency, 1979) predate all usable
implementations by decades -- the vocabulary is older than the CPUs that
[finally](/glossary/) honoured it correctly.

## 1. The operation set

Four operations cover nearly everything:

- **load / store**: read or write the whole word indivisibly. No tearing:
  another core never sees half of a stored value.
- **fetch-and-add (FAA)**: read, add, [return](/glossary/) the old value as one step.
  The workhorse of counters and ticket locks.
- **compare-and-swap (CAS)**: if the current value equals an expected one,
  write a new one and report success; otherwise report failure with the
  observed value. The universal building block -- any read-modify-write
  (queues, stacks, lock acquisition) compiles to a CAS retry [loop](/glossary/).

On x86 these lower to `mov`, `lock xadd`, `lock cmpxchg`; on ARM to `LDXR`/
`STXR` pairs or the newer LSE single instructions. The retry loop is the
shape to internalise: CAS *tries*, it does not wait, so contention shows up
as retry storms, not as queueing.

## 2. Why ordering exists: the store buffer

When core 1 executes `store A; store B`, B may leave the core first: the
stores sit in the **store buffer** while the core keeps executing, and the
coherence protocol drains them asynchronously. Compilers do the same in
software -- reordering, sinking, and hoisting accesses under the as-if rule.
Each thread still sees its *own* operations in program order; the chaos is
only visible across threads. Two consequences define the whole chapter.
First, atomicity alone is worth little: an atomic store of a flag and a
plain store of a payload can arrive at the reader in the "wrong" order, so
the reader sees the flag but stale data. Second, ordering annotations exist
precisely to fence specific pairs: they constrain what the [compiler](/glossary/) and the
coherence machinery may do *relative to* a particular access, at a
particular cost.

## 3. The ladder: Relaxed, Acquire/Release, SeqCst

**Relaxed** buys atomicity and nothing else: no ordering guarantees relative
to any other access. Legal uses are counters and statistics whose value is
eventually-consistent by nature -- nobody makes a correctness decision on
the ordering of the increments.

**Release** (on a store) promises: every write *before* this store, in
program order, becomes visible before it. **Acquire** (on a load) promises:
every read *after* this load sees everything the matched release published.
They form a lock: the publisher does `store(data); store(flag, 1,
release)`, the consumer does `load(flag, acquire); load(data)` -- and if
the consumer's flag load returns 1, the data load is guaranteed fresh. One
release pairs with one acquire on the same location and a happens-before
edge forms between them; that edge is the entire contract, and it is
exactly what a mutex does at lock and unlock.

**SeqCst** additionally places the access in a single total order that all
threads agree on. It is required only when correctness depends on two or
more atomics being ordered *the same way everywhere* -- the Dekker
pattern: two threads each store a flag then load the other's. Under
Acquire/Release both stores can "win", both loads can read 0, and the
critical section runs twice; only SeqCst (or an explicit fence) forbids
it. Defaulting everything to SeqCst is safe and slower -- on x86 the cost
is mostly in seqcst *stores* (a full barrier), while relaxed/acquire loads
and release stores compile to plain `mov` there. On weakly-ordered ARM the
differences reach real fences on every rung.

## 4. What the compiler may and may not do

The compiler may reorder two relaxed atomics with each other, merge
redundant ones, or hoist an atomic load out of a loop if it cannot prove
the value changes -- the classic "spinning on a non-volatile flag becomes
an infinite loop" bug, which is why spin loops need at least relaxed
atomics (or `volatile`, which forbids elision but provides no
inter-thread ordering and is *not* a substitute). It may not invent an
atomic access that was not written, split one into many, or reorder across
an acquire/release edge in a way that breaks a happens-before chain. The
as-if rule applies per-thread: any transformation is legal as long as a
*single-threaded* [observer](/glossary/) cannot tell -- cross-thread visibility is what
the orderings buy back.

## 5. ABA and the mitigation menu

CAS compares values, not histories. If a thread reads A, stalls, and by
the time its CAS runs the value went A to B back to A, the CAS succeeds --
yet the world changed underneath it (the classic victim is a freelist:
the "same" node is now a different live [object](/glossary/)). Mitigations, in order of
practicality: **tagged versions** (pack a counter into the same machine
word -- wide pointers or a generation number -- so a revisit changes the
tag); **epoch-based reclamation** (readers announce their epoch; memory is
freed only when no older epoch can still hold references); **hazard
pointers** (each reader publishes the addresses it is using, and
reclamation defers on collision). All three defer or detect destruction
instead of preventing it -- the problem is fundamentally "CAS cannot see
time", and every fix adds bookkeeping.

## 6. The cost model: contention and cache-line ping-pong

Uncontended, an atomic is cheap: a relaxed load or release store is a
plain move on x86, an FAA is ~15 to 40 cycles. Contended, the atomic is a
coherence event: every FAAs on one line invalidates every other core's
copy, and $N$ writers serialize on a single line -- chapter 1's false
sharing, now with a counter in the victim's seat. The scaling law is
brutal: an 8-thread counter on one cache line can run *slower* than one
thread. The fixes are architectural, not tactical: pad and align hot
atomics onto their own lines, or eliminate sharing (per-thread counters
summed on read turns the hot path into local traffic and the sum into a
cold-path walk).

## 7. Lock-free: when it is worth it (rarely)

The honest accounting: a correct lock-free structure needs ordering
proofs, ABA machinery, a memory-reclamation story, and (in Rust)
`unsafe` with a soundness [argument](/glossary/) -- versus a mutex you can read and a
padded lock line you can measure. Lock-free wins are real but narrow:
single-producer/single-consumer rings (bounded queues with a sequence
protocol, where each side owns its index and atomics hand slots across),
counters and flags (trivially lock-free, as above), and the guts of
allocators and schedulers written once by specialists. Meanwhile the
*default* answer is a well-padded `Mutex` -- correct, debuggable, and
faster than a badly-tuned lock-free structure under real contention,
because a waiting thread sleeps instead of burning cycles on CAS retries.
Progress guarantees (lock-free code cannot [deadlock](/glossary/); a mutexed thread can)
are the tiebreaker only when non-blocking progress is a requirement, not
a preference.

## 8. The file-system analogue: write-then-rename commits

The same contract exists one layer up, on the file system: a partial or
torn file is the reader's version of a data race. The durable-commit
pattern is **write to a temporary file, fsync it, rename it over the
target** -- `rename` within a filesystem is atomic: a reader observes
either the old file or the new one, never a mixture, which is exactly the
CAS-above-a-payload shape with the directory entry playing the flag. The
fine print is where correctness lives: without fsync *before* the rename,
the new content may not be durable when the rename lands (a crash can
replay a rename whose data was never written); without a subsequent
directory fsync, the rename itself may be lost. Weaker than atomics in one
way (no ordering ladder -- you fsync or you hope) and stronger in another:
the guarantee survives a power cut, which no cache-line coherence protocol
ever promised.

## 9. In this estate

- **uring-kit** (`~/dev/src/github.com/WyattAu/uring-kit/src/relay.rs`)
  is a bounded SPSC ring in the sequence-protocol style: the producer
  loads `head` Relaxed, checks `slot.sequence` with Acquire, publishes the
  payload, then marks the slot `Release` before advancing `tail` Relaxed
  -- the full ladder in twenty lines, with `unsafe impl Send/Sync`
  comments carrying the soundness argument. The single-producer contract
  is what lets the indices themselves be Relaxed: each index has exactly
  one writer, so no cross-thread ordering is needed *on the indices* --
  the slot sequences carry it.
- **clawdius** (`~/dev/src/github.com/WyattAu/clawdius/crates/clawdius-core/src/api/resource_budget.rs`)
  is the Relaxed case study: per-tenant budget counters
  (`session_count`, `total_messages`, `total_tokens_used`, ...) are
  `AtomicU64` incremented and read with `Ordering::Relaxed` -- nobody
  branches on the ordering of two increments, so atomicity alone is the
  right (and cheapest) purchase.
- **aperture-vault** (`~/dev/src/github.com/WyattAu/aperture-vault/crates/auth/src/sessions.rs`)
  commits its session store with the pattern of section 8: write the
  serialised store to a temporary path, then `std::fs::rename` it over the
  target -- a crash mid-write leaves the previous store intact, never a
  half-written one. **kestrel** (`~/dev/src/github.com/WyattAu/kestrel/crates/kestrel-storage/src/blob.rs`)
  hardens the same move for [concurrency](/glossary/): its blob commit tolerates the
  rename racing a concurrent writer, treating a pre-existing destination
  as success -- the CAS spirit applied to directory entries.

**Quick check.**
:::note[Quick check]

1. (E) Sort the four operations -- load, store, FAA, CAS -- into read-only, write-only, and read-modify-write, and identify the two that every real CPU implements as single instructions.
2. (E) A thread stores a payload, then sets a ready flag with `Relaxed`, and a reader spins on the flag. Construct the interleaving that hands the reader a stale payload, and name the pairing that fixes it.
3. (M) A producer publishes with a release store to an index; the consumer reads that index with acquire. Spell out exactly what the pair guarantees about the producer's earlier writes, and what it does not promise about its later ones.
4. (M) Two threads each store their own flag, then load the other's, and both may observe 0. Show why no Acquire/Release pairing prevents the double-entry, and identify the rung that does.
5. (M) A lock-free freelist pops node A, later frees it, and a second pop hands the same address back while a stalled thread's CAS still succeeds. Diagnose the failure mode and pick two mitigations, with the cost each adds.
6. (H) Eight threads `fetch_add` one shared `AtomicU64` at maximum rate. Predict the throughput shape as threads scale from 1 to 8, derive it from the coherence traffic on the line, and give the per-thread redesign.
7. (H) A colleague proposes replacing a padded `Mutex<Queue>` with a general MPMC lock-free ring. Give the honest accounting -- ordering proofs, ABA machinery, reclamation, retry storms under contention -- and the workload facts that would justify going ahead anyway.
8. (H) A config file must survive a crash at any instant. Lay out the write-temp-then-rename commit, the two fsync points it needs, and the torn-[state](/glossary/) window that remains if either is skipped.

<details class="wn-spoiler">
<summary>Nudges (slots 4 and 6)</summary>
<div class="wn-spoiler-body">

Slot 4: draw the two-thread grid -- each row stores then loads -- and ask what a happens-before edge keyed to *each thread's own flag* can possibly say about the other thread's store.

Slot 6: count what one fetch-add does to every other core's copy of the line, then ask what eight cores doing that concurrently share.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Loads are read-only and stores are write-only; FAA and CAS are read-modify-writes that return prior state. Loads and stores are single instructions everywhere, but the RMW pair is what every architecture must also provide indivisibly -- `lock xadd`/`lock cmpxchg` on x86, LSE atomics or LDXR/STXR loops on ARM -- because no amount of retrying from ordinary instructions manufactures atomicity.
**2.** The writer's payload store sits in its store buffer when the relaxed flag store (or its visible effect) drains first; the reader sees the flag set, proceeds, and loads the payload from its own stale cached copy -- the data race happens with zero non-atomic operations. The fix is the release/acquire pair on the flag: publication ordered after the payload, consumption ordered before the read.
**3.** The pair guarantees that every write the producer issued before the release store is visible to the consumer after its acquire load observes the new index -- a happens-before edge spanning the entire preceding region. It says nothing forward: writes issued after the release may still be in flight, so the consumer gets exactly the published prefix and must not assume the rest arrived.
**4.** Each thread's release store orders its own writes, but nothing links thread 1's load to thread 2's store in a single global order -- the two happens-before edges are keyed to different variables and simply never meet, so both loads legally read the initial 0 and both threads enter. Sequential consistency places both stores and both loads in one total order all threads agree on, which is the only rung that forbids the double-entry.
**5.** ABA: CAS compares values, not histories, so a value returning to its old number convinces the stalled thread the world never changed -- its "successful" push now corrupts a live object. Mitigations: pack a generation counter into the same word (a revisit bumps the tag and the CAS fails honestly), or defer reclamation with epoch/hazard schemes so a retired address cannot be recycled while any thread might still hold it -- bookkeeping on every operation, in both cases.
**6.** Flat, then cliff: one thread saturates its FAA throughput; two to eight do not scale because every operation invalidates the line in all other cores' caches -- each increment forces a coherence round-trip, so total throughput stays near the single-thread number while core count rises. The redesign is per-thread counters on padded, cache-private lines with the sum taken on read -- the hot path becomes purely local traffic.
**7.** The bill: a memory-ordering argument for every pair of operations, ABA tagging or reclamation machinery (epochs or hazard pointers) that ordinary queues do not need, retry storms under contention (failed CASes burn cycles a sleeping mutex thread does not), and a proof burden that demands model checking to trust. Going ahead is justified when the [queue](/glossary/) sits on a per-message hot path where mutex parking is measurably the bottleneck, the producer/consumer topology is fixed enough to specialise -- after Vyukov's bounded MPMC designs -- and verification tooling exists to check the result.
**8.** The commit: serialise to a temporary file, fsync that file, rename it over the target, then fsync the containing directory. The two fsync points are non-negotiable: skipping the pre-rename fsync can replay a rename whose data never reached disk -- a crash yields a valid directory entry pointing at garbage -- and skipping the directory fsync can lose the rename itself, reverting to the old file silently. What remains torn if either is skipped is durability, not atomicity: readers still never see a half-file, they may just see the wrong side of history.

The trap is treating the ordering ladder as bureaucratic decoration: the tempting shortcut is `SeqCst` everywhere on x86 where it hides cheaply -- until the same code lands on weakly-ordered ARM, where the unexamined orderings are real fences and the unexamined data race is real corruption. Order the accesses on purpose: Relaxed for counters, one Acquire/Release pair for publication, SeqCst only where two atomics must agree everywhere.

</div>
</details>
:::

## Cross-References

- [The Memory Hierarchy](/performance_engineering/the-memory-hierarchy/) -- false sharing and
  cache-line ping-pong, the coherence mechanics behind section 6's scaling cliff.
- [Smart Pointers and Ownership](/performance_engineering/smart-pointers-and-ownership/) -- the
  `Arc` increments and lock acquisitions this chapter explains from underneath.
- [Measuring Before Tuning](/performance_engineering/measuring-before-tuning/) -- the contention
  counters that decide whether your atomics are a problem before you reorder anything.
