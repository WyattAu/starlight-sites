---
date: 2026-12-21T00:00:00+00:00
title: "Heap Memory and Allocators: The Cost of new"
description: "What malloc and free actually do -- bins, arenas, fragmentation -- the allocation patterns that silently tax a hot path, and the fixes from reserve to arenas to custom allocators, with allocation audits from a real code estate."
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "Programming", "url": "https://programming.wyattau.com"}, {"name": "Performance Engineering", "url": "https://programming.wyattau.com/performance_engineering/"}, {"name": "Heap Memory and Allocators", "url": "https://programming.wyattau.com/performance_engineering/heap-memory-and-allocators/"}]
}
</script>

**The Defect.** Programmers treat allocation as free because the [syntax](/glossary/) is
free: `new`, `malloc`, `vec![]` all read like [variable](/glossary/) declarations. Each one
is a [function](/glossary/) call into a subsystem that must find a suitably sized hole,
update its bookkeeping, and remember enough to undo it later -- tens to
hundreds of nanoseconds per call, with a second bill at deallocation time. On
a hot path that allocates per request, per message, or per token, the
allocator quietly becomes one of the largest line items in the profile, and
it never appears in the source as anything but ordinary [object](/glossary/) creation.

**The One-Line Reveal.** [Stack](/glossary/) allocation is one arithmetic instruction;
[heap](/glossary/) allocation is a search problem -- and every search problem you can move
off the hot path is latency you get back.

**History.** Doug Lea's malloc (dlmalloc, 1987+) established the free-list
design every modern allocator still recognises. Wolfram Gloger added
arenas for multi-[thread](/glossary/) scaling; Jason Evans built jemalloc (2006) around
explicit size classes and per-thread caches, and Google's tcmalloc and
Microsoft's mimalloc pushed the same thread-cache idea further. The default
allocator on Linux, glibc's ptmalloc, is a descendant of that lineage -- good
enough for most programs, and replaceable through a stable [interface](/glossary/) when
your workload is not most programs.

## 1. Stack versus heap: the mechanics

When a function runs, its local variables live in a stack frame addressed
relative to the stack pointer. "Allocating" a local means subtracting its
size from the stack pointer register -- one instruction, often fused into the
function prologue. Deallocation is the inverse add at function exit. There is
no search: the frame's address was determined the moment the frame was
entered, its lifetime is bracketed by the call, and its memory is reclaimed
wholesale, in [constant](/glossary/) time, with zero bookkeeping. The stack is also cache
hot by construction: it is touched constantly, so its top pages almost always
reside in L1, and each frame reuses the same physical memory the last call at
that depth used.

The heap is the opposite contract: allocate at an arbitrary time, free at an
arbitrary later time, in any order. That freedom costs a manager. The
allocator maintains a ledger of which regions are live and which are free,
answers "where can I put $n$ bytes?" by searching that ledger, and updates it
on every allocation and every free. Even the cheapest path -- a size-[class](/glossary/)
hit in a per-thread cache -- is several instructions of bookkeeping plus a
cache line of allocator metadata that would not otherwise be touched. The
expensive paths involve a [lock](/glossary/), a bin search, or a system call
(`brk`/`mmap` to get more memory from the kernel, which is orders of
magnitude slower again).

The practical rule falls out directly: values whose lifetime matches a [scope](/glossary/)
belong on the stack, and heap allocation should be reserved for values that
outlive the scope, change size, or are too large to be safe on the stack
(the default stack is typically 1 to 8 MiB; a careless
`[[0u8; 8_388_608]]` on a worker thread ends the [process](/glossary/)). Every heap
allocation you can hoist to the stack is a search you delete.

## 2. What malloc and free actually do

A general-purpose allocator must serve any size, any lifetime pattern, any
thread count -- so it classifies. Requests are rounded up to **size classes**
(a 24-byte request may be served from a 32-byte slot), and free blocks are
kept in **bins** per class. A small allocation is typically:

1. Round the request up to a size class.
2. Check the thread-local cache for a free block of that class (lock-free on
   modern allocators; ptmalloc takes an arena lock here).
3. Pop a block, write the class and size into the block's header, [return](/glossary/).

The header is why "I asked for 24 bytes" never costs 24 bytes: rounding plus
overhead commonly bills 32, 48, or 64. `free` is the mirror image -- identify
the class, push the block back onto the freelist, occasionally coalesce
neighbours. Both paths touch allocator metadata that lives interleaved with
your data, so a workload streaming through millions of small objects also
streams through millions of bookkeeping lines, displacing your working set.

Two failure modes of the ledger deserve names. **Internal fragmentation** is
the waste inside an allocation: the difference between the class size and
the request. **External fragmentation** is waste in the freelist itself:
enough total free memory exists, but never in contiguous runs big enough for
the next large request, so the allocator goes back to the kernel for more
while holding usable holes. Large requests (above the mmap threshold,
typically 128 KiB) bypass the bins and go straight to `mmap`, whose pages
come back to the kernel in full at free time -- which is why huge
allocations can be *cheaper per byte* than modest ones.

## 3. Allocation patterns that hurt

**Frequent small allocations.** The per-object `new` is the classic tax: a
parser allocating a 24-byte AST node per token pays the size-class round-up,
the cache lookup, the header write, the eventual free, and the metadata
cache misses -- all multiplied by token count. The allocator's own [state](/glossary/)
grows with the churn, and the deallocation side is the one people forget:
`free` costs roughly as much as `malloc`, so "allocation-heavy" really means
"malloc-and-free-heavy".

**Reallocation growth.** A `Vec`/`std::vector` grown by repeated `push`
doubles capacity as it fills: the $n$-th growth allocates a new block, copies
every element, and frees the old one. The doubling makes the amortised cost
$O(1)$ per push, which is why the policy exists, but a [loop](/glossary/) that pushes a
million elements performs about twenty full copies of ever-larger buffers,
and each abandoned block fragments the heap a little. Grown by ones instead
of doubling (some resizable containers in other languages do this), the same
loop would be $O(n^2)$ in copying. The fix is not a different container; it
is telling the container the target size up front.

**Pointer chasing.** Objects scattered across the heap one `new` at a time
end up on allocator-distant addresses, so traversing them is a cache miss per
hop -- chapter 1's linked-list story. This is where allocation and layout
meet: the fix (contiguous storage, indices instead of pointers, arenas that
allocate siblings together) is an allocation decision that repairs a memory
hierarchy problem.

## 4. The fixes: reserve, pool, reuse

**Reserve up front.** If the final size is known or bounded, say so:
`Vec::with_capacity(n)` in Rust, `reserve(n)` in C++, `make([]T, 0, n)` in
Go. One allocation replaces twenty, and the container never reallocates past
its last growth. This is the cheapest of all the fixes because it is a
one-line change with no design cost.

**Arenas and pools.** An **arena** (bump allocator, region, monotonic
buffer) owns a large slab and hands out pointers by advancing an offset --
allocation degenerates to `ptr = base + used; used += n`, a couple of
instructions with no per-object bookkeeping at all. Freeing is wholesale:
drop the arena when the request, frame, or parse finishes. The contract that
makes it work is *lifetime uniformity* -- everything allocated from the
arena dies together. A **pool** (fixed-slot free list) is the same idea for
steady-state churn: pre-allocate $k$ equal objects, lend and return slots.
Pools trade allocation latency for a capacity contract: when the pool is
empty you either block or fall back, so sizing it is part of the design.

**Object reuse.** Resetting a buffer instead of reallocating it keeps the
memory hot in cache and the allocator out of the loop entirely. This is
where the sharpest systems code lives -- and where bugs live too
(use-after-reset aliasing), so it earns its place only where the profile
says so.

## 5. Custom allocators

C++ has the most developed machinery: every container is parameterised on an
allocator type, and since C++17 `std::pmr` provides ready-made policies --
`monotonic_buffer_resource` (an arena over a stack or member buffer) and
`synchronized_pool_resource` (a pool) -- selected at the *type* level, so a
`std::pmr::vector` wired to a request-scoped arena needs no global state.
Rust takes the opposite seam: the `GlobalAlloc` trait swaps the *global*
allocator (jemalloc, mimalloc) for the whole process, and the generic
`alloc` trait or crates like `bumpalo` give container-local arenas where you
need them. The global seam is easier to adopt and measure; the type-level
seam lets two subsystems in one process use different policies safely. Both
exist so the allocator can be *matched to the workload* -- allocation-heavy
server, parser, or batch job -- instead of accepted as weather.

## 6. When the default allocator is fine

The counterpoint, and it matters: most programs should never think about
this. A CLI tool, a build script, a report generator -- their allocation
counts are small and their hot paths are elsewhere. The default allocator is
also far better than its reputation on mixed workloads, and a custom
allocator is a real cost: a new failure mode (pool exhaustion, arena
lifetime bugs), tuning surface, and portability baggage. The discipline is
chapter 2's: measure, find allocations on a hot path, then reach for
`with_capacity` (free), then arenas or a global allocator swap (bounded,
measurable). Pre-optimising allocation in cold code buys a profiler
anomaly of its own -- time spent building infrastructure that changes
nothing observable.

## 7. In this estate

- **uring-kit** (`~/dev/src/github.com/WyattAu/uring-kit/src/buffer.rs`)
  is the pool pattern in production form: `BufferPool::new(capacity,
  buf_size)` pre-allocates every slot as an exact-size `Box<[u8]>` up front
  and comments the intent outright -- "the hot path never calls `malloc`".
  Slots have stable addresses so the kernel can be handed them once
  (`IORING_REGISTER_BUFFERS`); a LIFO `Vec<u32>` free list lends and
  returns slot indices, an operation that is a `pop` and a `push`, not an
  allocator round-trip. Exhaustion is handled by backpressure
  (`take` returning `None`), not by silently growing the pool.
- **fetch-kit** (`~/dev/src/github.com/WyattAu/fetch-kit/src/middleware/chain.rs`)
  shows the reserve fix at chain-construction time: the middleware
  collection is built with `Vec::with_capacity(self.middleware.len() + 1)`,
  sized exactly for the chain plus the appended default -- one allocation,
  no growth doubling, on a path that runs for every client built.
- **aperture-vault** (`~/dev/src/github.com/WyattAu/aperture-vault/crates/cas/src/lib.rs`)
  reserves for a different shape: a hex encoder starts from
  `String::with_capacity(Self::LENGTH * 2)` because the output length is a
  [pure function](/glossary/) of the input -- the case where with_capacity is not an
  estimate but an exact bill.
- **clawdius** (`~/dev/src/github.com/WyattAu/clawdius/crates/clawdius-core/src/llm/cache.rs`)
  shows the cost side of reuse: every cache hit returns `entry.response.clone()`,
  a full deep copy of a stored completion, allocating on the read path of
  the hottest cache in the system. Correct and simple -- and the first
  place a profiler would point if cache traffic ever dominated.

**Quick check.**
:::note[Quick check]

1. (E) Trace what happens for `let v = vec![0u8; 4096]` in Rust: which parts of `v` live on the stack, which live on the heap, and which single bookkeeping record makes the eventual `free` possible?
2. (E) Contrast frame exit with heap free: why does returning from a function reclaim its locals in constant time with no search, while freeing one heap object runs a non-trivial procedure?
3. (M) A parser allocates one 24-byte node per token over 10 million tokens. Itemise the per-node costs beyond the payload bytes under a size-class allocator, and identify which cost survives even after the node is freed.
4. (M) A `Vec` grows from one element to 1,024 by repeated push under the doubling policy. Count the reallocations, tally the total elements copied, and compare both against a single `with_capacity(1024)` construction.
5. (M) Design A returns a freshly allocated 64-byte response object per request; design B lends slots from a pre-sized pool of 1,024. Compare them under throughput, then state the new failure mode B introduces and the knob that manages it.
6. (H) A service's RSS climbs under load and never returns to baseline after idle. Walk the two fragmentation mechanisms that produce such a floor, and name the allocator feature or tuning knob that masks each one.
7. (H) For a request-scoped parse, describe the monotonic arena contract: the operation allocation becomes, why wholesale teardown is safe, and the workload property that must actually hold for that safety to be true.
8. (H) Compare selecting an allocation policy via C++ `std::pmr` types versus a process-global `GlobalAlloc` swap in Rust: where the choice is made, what mixing policies costs in each, and when the global swap is the pragmatic pick.

<details class="wn-spoiler">
<summary>Nudges (slots 4 and 7)</summary>
<div class="wn-spoiler-body">

Slot 4: the doubling schedule is 1, 2, 4, ... up past 1,024; add up what got copied at each step and notice the total is close to the final length itself.

Slot 7: wholesale teardown is only sound if nothing outlives the arena -- ask what code pattern quietly breaks that premise and how a borrow checker or a discipline review catches it.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** The stack holds the three-word control structure -- pointer, capacity, length -- while the 4,096 payload bytes come from the allocator and sit behind the pointer. The eventual `free` is possible because the header the allocator wrote in front of the block records the size class and the owning arena, so deallocation needs no help from the value itself.
**2.** A frame's extent is fixed at call time, so exit restores the stack pointer -- one arithmetic instruction, no state consulted. Heap free must find the owning arena or bin, write coalescing and freelist metadata, and possibly notify a thread cache: a procedure, not an instruction, because the allocator's ledger must stay consistent with an arbitrary free order.
**3.** Per node: class round-up from 24 to 32 bytes, freelist cache lookup, header write, plus the free-side push back onto the freelist -- and the metadata cache misses on both sides. What survives freeing is the 8 bytes of internal fragmentation and the allocator bookkeeping lines still occupying the heap, which is why RSS ratchets rather than returning.
**4.** The schedule is 1, 2, 4, 8, ..., 1,024: ten reallocations past the initial one, and the copies sum to roughly 1,023 element moves -- nearly the entire final buffer is copied once in total. `with_capacity(1024)` performs one allocation and zero copies; the growth loop's real bill is the ten abandoned blocks it scatters across the heap.
**5.** A pays allocation plus free plus header traffic per request; B pays a freelist pop and push, so its per-request allocator cost is near zero and its tail latency is stable. B's new failure mode is pool exhaustion -- the pool is a capacity contract, so sizing is now a load question, managed by a backpressure or fallback knob rather than by unbounded growth.
**6.** Internal fragmentation: freed small blocks stay stranded in their size classes, unavailable for the big allocations the next phase wants. External fragmentation: free memory exists in total but not in contiguous runs, so the allocator fetches fresh pages anyway. Thread caches and size-class tuning mask the first; `MALLOC_TRIM`/arena decay or an mmap-backed large-allocation threshold hides the second -- neither returns the memory to the OS on their own schedule.
**7.** Allocation becomes an offset bump: advance a cursor, return the old position, no per-object metadata at all. Teardown resets one cursor because the arena owns the whole slab and every object in it dies together. The property that must hold is lifetime uniformity -- nothing allocated from the arena escapes the request -- and the quiet breaker is a value stored somewhere longer-lived, which ownership types or review must rule out.
**8.** pmr selects policy in the type: two containers in one process can sit on different resources safely, but every API boundary the arena crosses must carry the type. `GlobalAlloc` is one process-wide choice, so libraries get the benefit with zero interface churn -- and no way to opt out. The pragmatic pick for "the whole server allocates too much" is the global swap; pmr earns its cost per request-scoped subsystem.

The trap is treating allocation as free because its syntax is free: the instinct is to sprinkle `new` wherever a value is convenient, when the actual cost is a search-and-bookkeep pair on each side of every object -- and the fix is almost always one line of capacity or one owned slab, not a new container.

</div>
</details>
:::

## Cross-References

- [The Memory Hierarchy](/performance_engineering/the-memory-hierarchy/) -- pointer chasing and
  locality, the reasons scattered allocations cost misses and not just nanoseconds.
- [Measuring Before Tuning](/performance_engineering/measuring-before-tuning/) -- the allocation
  counters and profilers that decide whether any of this chapter applies to you.
- [Smart Pointers and Ownership](/performance_engineering/smart-pointers-and-ownership/) -- who
  frees the allocation, the other half of the contract this chapter assumes.
