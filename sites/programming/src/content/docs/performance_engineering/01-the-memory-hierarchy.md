---
date: 2026-12-20T00:00:00+00:00
title: "The Memory Hierarchy: Why the CPU Waits"
description: "Cache lines, locality, false sharing, and the AoS-vs-SoA decision -- the performance chapter where the hardware's latency numbers become software design rules, with case studies from a real code estate."
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "Programming", "url": "https://programming.wyattau.com"}, {"name": "Performance Engineering", "url": "https://programming.wyattau.com/performance_engineering/"}, {"name": "The Memory Hierarchy", "url": "https://programming.wyattau.com/performance_engineering/the-memory-hierarchy/"}]
}
</script>

**The Defect.** Most programmers reason about performance as if the CPU executes
instructions at a uniform speed. It does not. A modern core can execute several
instructions per nanosecond -- and then stall for a hundred nanoseconds waiting
for one value to arrive from memory. The gap between compute and memory access
is the single most important fact in software performance, and almost none of
it is visible in source code. This chapter gives the hardware model that turns
invisible stalls into design decisions.

**The One-Line Reveal.** The CPU does not fetch bytes; it fetches 64-byte cache
lines -- so the unit of memory cost is not the field you read but the neighbourhood
you dragged along with it.

**History.** The latency gap opened gradually and then suddenly: through the
1990s CPU clocks and DRAM latencies tracked each other loosely, and compilers
could hide the difference. The disparity then widened by orders of magnitude
while cache sizes grew to compensate. The term "the memory wall" was coined by
Bryan Black and colleagues in 1995; every performance technique in this track
is a negotiation with it. Hennessy and Patterson's revised edition (2019)
retitled their theorem: since the "iron law" of performance is dominated by
memory stalls, the architect's job is to move bytes less often.

## 1. The latency numbers

<div class="table-wrap">

| Resource | Typical latency | Human scale |
| --- | --- | --- |
| One CPU cycle | ~0.3 ns | one heartbeat |
| L1 cache hit | ~1 ns | one heartbeat |
| L2 cache hit | ~4 ns | one heartbeat |
| L3 cache hit (shared) | ~15-40 ns | one heartbeat |
| DRAM access | ~60-100 ns | one heartbeat |
| NVMe SSD read | ~50-150 us | one breath |
| Network round-trip (same region) | ~0.5-2 ms | one breath |

</div>

The table's last column is the standard trick: scale each latency up to human
time and the hierarchy becomes intuitive. If one cycle is one heartbeat, a DRAM
access is several minutes of waiting -- and a network round-trip is a coffee
[break](/glossary/). Every optimisation in this track is a way to avoid some rung of that
ladder, and every rung avoided is worth 10-100 rungs below it.

Two consequences follow immediately. First, the CPU is not "fast" or "slow" --
it is fast at compute and slow at waiting, and most real workloads are mostly
waiting. Second, the hierarchy is why the same [algorithm](/glossary/) can run 10x faster by
reordering data without changing a single operation: the operations are the
same; the cache misses are not.

## 2. Cache lines: the unit that matters

The CPU never fetches single bytes. It fetches **cache lines** -- 64 contiguous
bytes on every mainstream x86 and ARM part -- and a line is the unit of
everything: filling, eviction, coherence traffic, and false sharing.

Reading one `u32` from a cold region costs the same as reading all 16 `u32`s in
its cache line, because all 16 arrive together. This makes **sequential access
nearly free** and **pointer-chasing catastrophically expensive**: each hop
through a pointer lands in a different line, and each line is a fresh miss.
A [linked list](/glossary/) traversal is a sequence of guaranteed cache misses; a contiguous
[array](/glossary/) scan of the same element count is one miss per 16 elements.

Design rule: the structure of your data in memory should match the shape of
your access. Consecutive access to consecutive memory is the contract the
hardware is optimised to honour.

## 3. Locality: spatial and temporal

**Temporal locality** -- if you used it recently, you will use it again (it is
still in the cache). **Spatial locality** -- if you used it, you will use its
neighbours (they came along in the same line). Loops harvest both automatically
when data is laid out contiguously and processed in order; anything that breaks
the pattern -- interleaved pointers, random indexing, hashing mid-[loop](/glossary/) --
pays full price.

## 4. Sets, associativity, and conflict misses

A cache is organised as sets: a line's address maps to exactly one set (the
low bits select the line within the set, the next bits select the set). Each
set holds a few lines (8-16 way associativity). If more than `way count`
hot lines map to the same set, they evict each other in a loop -- a **conflict
miss**, the nastiest kind because it hits even with tiny working sets.

The classic demonstration: stride an array at exactly the cache-line count
times the set count. A 4,096-byte stride (64 lines x 64 sets in a
16-way 32 KiB L1) touches the same set every time -- an array of 8 MB walks
only 16 lines' worth of cache. Padding or permuting the stride fixes it.

## 5. False sharing: two threads, one line

False sharing is the [concurrency](/glossary/) bug that shows up as a 10x slowdown with no
data race. Two threads increment two *different* counters that happen to sit
in the same cache line. Each increment invalidates the other core's copy of
the line; the line ping-pongs between the cores through the coherence
protocol; the counters' arithmetic is trivial but the traffic is a cache miss
per write.

The fix is to pad each counter to its own cache line (align to 64 bytes) -- or
better, restructure so each [thread](/glossary/) owns disjoint data. Rust exposes this as
`#[repr(align(64))]`; C++ as `alignas(64)`. The diagnosis comes from chapter
2's counters: elevated LLC traffic with tiny working sets is the signature.

## 6. AoS vs SoA: the layout decision

Given a particle system with position, velocity, and mass, there are two ways
to lay out N particles:

**Array of Structs (AoS)** -- one struct per particle, fields interleaved:

```c
struct Particle { float x, y, z, vx, vy, vz, mass; };
struct Particle particles[N];
```

**Struct of Arrays (SoA)** -- one array per field:

```c
struct Particles {
    float x[N], y[N], z[N];
    float vx[N], vy[N], vz[N];
    float mass[N];
};
```

A loop that only updates positions touches three fields per particle. In AoS
each 64-byte line carries 16 bytes of wanted data and 48 bytes of dead weight
-- 25% cache utilisation. In SoA each line is 100% wanted data -- four times
the throughput from the same instructions. Vectorisation compounds it: SIMD
loads in SoA are contiguous and dense; in AoS they need gathers.

When AoS wins: the workload reads *whole* records (a particle's full [state](/glossary/) at
once) or the records are small and dense already. When SoA wins: the workload
processes *one field across many records* -- the hot loop's shape decides the
layout, which is why the decision belongs after the hot path is measured
(chapter 2).

## 7. TLB and huge pages

Every memory access also walks the **page table** to translate virtual to
physical addresses. The TLB caches those translations; a TLB miss on a
random-access workload can cost as much as an L2 miss. Huge pages (2 MiB
instead of 4 KiB) shrink the page-table depth and the TLB pressure for
large, contiguous working sets -- which is why databases and allocators care
about them.

## 8. In this estate

- **simd-tokenizer** (`~/dev/src/github.com/WyattAu/simd-tokenizer/src/swar.rs`)
  implements SWAR -- SIMD within a register: it loads 8 bytes per `u64` via
  `chunks_exact(8)` and applies lane-arithmetic to detect whitespace across all
  lanes at once, relying on the observation that per-lane addition cannot
  carry into the next lane. It is the cache-line principle taken to its limit:
  the data layout makes the "SIMD" possible without a single intrinsic.
- **tantivy-ext** (`~/dev/src/github.com/WyattAu/tantivy-ext/src/engine.rs`,
  `query.rs`) extends the tantivy search engine, whose inverted index stores
  posting lists as compressed, contiguous blocks -- the canonical
  locality-first data structure: query evaluation streams down posting lists
  that were built to be read sequentially.
- **crawlkit** (`~/dev/src/github.com/WyattAu/crawlkit/src/`) shows the
  working-set side: its crawl loop holds the frontier, the per-page state, and
  the analyser buffers -- three live structures whose layout determines whether
  the hot loop is a cache resident or a DRAM tourist.

**Quick check.**
:::note[Quick check]

1. (E) State the cache-line size on mainstream x86 and ARM, and explain why reading one `u32` from a cold region costs no more than reading sixteen.
2. (E) Explain the difference between temporal and spatial locality, and give one design choice that harvests each.
3. (M) Compute the cache utilisation of a hot loop that touches only the `mass` field of a 28-byte `Particle` struct stored as AoS, and the same loop over a SoA layout.
4. (M) Why does a linked-list traversal generate a cache miss per hop when an array scan of the same length does not?
5. (M) Two threads increment `counters[0]` and `counters[1]` of a `u64` array, and throughput collapses. Name the phenomenon, its mechanism, and the two-line fix.
6. (H) An array is strided at exactly 4,096 bytes between accesses on a 32 KiB 16-way L1. Explain why the working set behaves as if it were 16 lines, and design a layout fix.
7. (H) Decide AoS vs SoA for a particle system where the hot loop reads position and velocity but writes nothing, and justify from the cache-line arithmetic.
8. (H) Explain why a database's random-index workload stresses the TLB as well as the cache, and what huge pages change.

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 7)</summary>
<div class="wn-spoiler-body">

Slot 3: a 64-byte line holds a fixed number of bytes; count how many of those bytes the loop actually reads in each layout, then divide.

Slot 7: the layout question is "which bytes live together" -- let the fields the loop reads together share lines, and separate the rest.

</div>
<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** 64 bytes on every mainstream x86 and ARM part. The cache fills, evicts, and coherence-checks in whole lines, so a single cold `u32` read drags all 64 bytes of its neighbourhood into L1 -- the other fifteen `u32`s in that line arrive at no additional cost.
**2.** Temporal locality means a recently used value is still cached and will be reused cheaply; spatial locality means its neighbours arrived in the same line and will be read cheaply. Sequential array scans harvest both at once; restructuring data so related fields sit together harvests spatial locality deliberately.
**3.** AoS: a 28-byte struct packs 2.3 structs per 64-byte line, so reading one `mass` field per particle uses roughly 28 of every 64 bytes fetched -- about 44% utilisation. SoA: the `mass` array packs 16 floats per line -- 100% utilisation. The SoA loop runs about 2.3x fewer misses for the same work.
**4.** Each hop follows a pointer to a node allocated at a different time and address, so successive nodes almost never share a cache line. The array scan reads 16 consecutive elements per line; the list pays a full memory latency per element with nothing else useful arriving.
**5.** False sharing: both counters occupy one 64-byte line, so every increment invalidates the other core's cached copy and the line ping-pongs through the coherence protocol. The fix is padding each counter to its own line via alignment, or giving each thread disjoint data entirely.
**6.** A 4,096-byte stride maps to the same set on every access in a 32 KiB 16-way L1, so only 16 lines of that set hold the entire working set -- each access evicts the next. The fix is padding each element past the stride, or restructuring so consecutive accesses land in different sets.
**7.** SoA: the loop reads two [float](/glossary/) fields across many particles, so SoA packs 16 wanted floats per line while AoS interleaves them with unused mass and index fields. The arithmetic says SoA runs four times fewer misses, and vectorisation compounds the advantage.
**8.** Every random index walk also misses the TLB -- the page-table walk adds latency on top of the cache miss, and a random working set touches many pages. Huge pages shrink the page-table depth and raise TLB coverage, so large random-access structures keep their translations cached.

The trap is optimising compute before memory: the instinct is to count
arithmetic operations and shave instructions, when the actual cost is the
cache misses the data layout forces -- a 25% cache utilisation loop is memory
bound no matter how tight the arithmetic is.

</div>
</details>
:::

## Cross-References

- [Measuring Before Tuning](/performance_engineering/measuring-before-tuning/) -- the counters that
  prove a memory-bound hypothesis before you reorganise anything.
- [Batching](/performance_engineering/batching/) -- the same amortisation principle applied to I/O.
