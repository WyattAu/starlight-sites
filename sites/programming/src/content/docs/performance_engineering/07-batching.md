---
date: 2026-12-20T00:00:00+00:00
title: "Batching: The Fixed Cost You Forgot You Were Paying"
description: "Per-operation fixed costs amortize across batch size -- the cost model, batching at every layer from syscalls to database commits, the anti-patterns, and how to measure the batch-size curve instead of guessing it."
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "Programming", "url": "https://programming.wyattau.com"}, {"name": "Performance Engineering", "url": "https://programming.wyattau.com/performance_engineering/"}, {"name": "Batching", "url": "https://programming.wyattau.com/performance_engineering/batching/"}]
}
</script>

**The Defect.** Nearly every expensive operation in computing carries a
fixed cost that does not scale with how much useful work the operation
does: the syscall entry, the TCP handshake, the transaction commit, the
fsync, the per-row parse. Pay that fixed cost once per item and the bill
is all overhead. Pay it once per hundred items and overhead becomes a
rounding error. Batching is the recognition that the fixed cost exists --
and the discipline of choosing the batch size deliberately rather than by
accident.

**The One-Line Reveal.** The fixed cost never disappears; batching only
divides it. The whole question is: over what denominator, paid with what
latency?

**History.** Batching predates software: freight, batch chemical
processing, and punch-card decks all priced setup against run. In
software it arrived with the first disk controllers (seek once, write
many) and has been rediscovered at every layer since -- TCP's Nagle
[algorithm](/glossary/) (1984), database group commit, log-structured merge trees
(O'Neil et al., 1996), and now io_uring, whose ring is a batching surface
by construction (chapter 6).

## 1. The universal principle and its curve

Model one operation as fixed cost $F$ plus marginal cost $c$ per item. A
batch of $B$ items costs $F + cB$, so per-item cost is

$$
\text{per-item} = \frac{F}{B} + c,
$$

which falls steeply at small $B$ and flattens to the floor $c$ as $B$
grows. The flattening is the point: once $F/B$ is negligible, larger
batches buy almost nothing. If a commit costs $F = 10$ ms of fsync and
marginal work is $c = 0.1$ ms per row, a batch of one pays $10.1$ ms per
row; a batch of 100 pays $0.2$ ms per row -- a fifty-fold gain; a batch
of 10,000 pays $0.101$ ms -- a further gain of under two. Most of the
curve's benefit is collected in its first elbow.

Batching trades latency for throughput, and the trade has two distinct
forms:

- **Size-triggered flush:** wait until $B$ items accumulate. At arrival
  rate $\lambda$, the average fill delay is $\frac{B}{2\lambda}$ -- double
  $B$ and you double it.
- **Timeout-triggered flush:** wait up to $T$. The average item waits
  roughly $\frac{T}{2}$, and the timeout bounds the tail.

The operating point sits where the throughput knee meets the latency
budget: large enough that $F/B$ has collapsed, small enough that fill
delay stays inside the SLO. Everything else in this chapter is that one
curve wearing different uniforms.

## 2. Batching at each layer

**Syscalls.** A syscall pair costs microseconds; one hundred small reads
cost one hundred trips. io_uring queues SQEs as memory writes and flushes
many per submit -- and chains linked operations so a read feeds a write
with no userspace round trip in between (chapter 6). The ring turned
"batch the syscalls" from a program-structure burden into the hardware's
natural mode.

**Network.** TCP already batches: Nagle's algorithm coalesces small
writes into full segments, waiting for an outstanding ACK before sending
a partial one. The discontents are legendary -- Nagle plus delayed ACK
can serialize a stream into one segment per ~40 ms when the pattern is
write-wait-write, a pathology that turns interactive protocols into
slideshow. Hence `TCP_NODELAY` for latency-sensitive paths (chapter 6's
`set_nodelay`). The *application* layer batches differently: HTTP
keep-alive amortizes the handshake across many requests on one
connection; pipelining and HTTP/2 multiplexing amortize round trips by
having requests in flight concurrently rather than strictly queued.

**Database.** One multi-row `INSERT` with 500 rows pays one parse, one
plan, one round trip, one index update pass -- where 500 single-row
statements pay all of it 500 times, typically 10-100x slower in total.
Transactions batch at a lower layer still: N commits grouped into one
fsync (group commit) pay the disk once while preserving the guarantee
that every transaction in the group is durable when the fsync returns.
Durability [semantics](/glossary/) survive batching here; it is the *ordering* that
becomes group-granular.

**Writes.** Log-structured storage turns random writes into sequential
ones by batching: mutations land in a memory table and a memtable-sized
batch is flushed as one sequential run, with compaction merging runs in
the background. Write-amplification is the batch ledger made explicit:
each byte is rewritten a bounded number of times, chosen by the sizing
of the batches.

The layers compose. A batched application writing into a ring that
flushes once per poll, against a database whose group commit shares one
fsync across concurrent transactions, onto a log-structured disk: each
level divides a *different* fixed cost, so the gains multiply rather
than double-count. The corollary is diagnostic, too -- when a batched
system is still slow, walk the [stack](/glossary/) until you find the layer still
paying per item; that is the one whose fixed cost you have not divided.

## 3. The anti-patterns

- **Unbounded batches.** A [queue](/glossary/) with no size cap accumulates without
  limit under load. The failure is dual: memory grows until something
  dies, and when the giant batch [finally](/glossary/) runs it holds a [lock](/glossary/), a
  transaction, or a connection for seconds -- stalling everything behind
  it and stampeding replicas and timeouts. Bound the batch, and bound the
  queue feeding it; excess arrivals get rejected or shed *fast*.
- **Latency cliffs.** Timeout-triggered flushers have a sharp cliff: any
  item unlucky enough to arrive just after a flush waits the full $T$.
  If $T$ is set from a throughput wish rather than a latency budget, the
  p99 takes the fall. Set $T$ from the SLO first.
- **Head-of-line blocking.** One slow, huge, or poisoned item in a batch
  delays every item behind it. Per-item timeouts, size caps, and
  poison-pill quarantine are the defenses; batches of one recoverable
  failure are the fallback.
- **Retry amplification.** Naive retry of a whole batch re-executes the
  succeeded prefix -- the load multiplies precisely when the system is
  already struggling. The discipline: make batches idempotent or
  resumable, retry with exponential backoff, jitter, and a hard ceiling.

## 4. Finding the batch size: measure the curve

The batch size is an empirical [constant](/glossary/), not a design opinion. Measure
throughput and p99 latency across batch sizes -- 1, 2, 4, 8, ... to the
saturation point -- and read the curve:

1. Throughput rises toward an asymptote (the $F/B \to 0$ region); latency
   rises roughly linearly past the knee.
2. The knee is where $F/B$ stops mattering: doubling $B$ beyond it moves
   throughput by a percent and latency by the doubling.
3. Choose the smallest batch size at or past the knee whose fill delay
   fits the latency budget -- then halve your confidence and re-measure
   under production-shaped arrival patterns, not uniform synthetic ones.

Re-measure when the workload or the storage changes. The curve moves;
a constant chosen two years ago is a rumor.

## 5. In this estate

- **crawlkit** (`~/dev/src/github.com/WyattAu/crawlkit/crates/crawlkit-engine/src/backpressure.rs`)
  bounds the in-flight batch with a [semaphore](/glossary/): `BackpressureController`
  issues permits up to `max_concurrent`, producers block when the
  permits are out, and bounded channels carry the results -- the crawl
  engine in `crawl_engine/mod.rs` wraps its fetch [loop](/glossary/) in the same
  pattern (`Semaphore::new(concurrency)`). This is the anti-anti-pattern
  in code: the "batch" of concurrent fetches has a hard ceiling, so a
  burst of work becomes backpressure instead of an outage.
- **starlight-sites** (`search-api/build-search-index.js`) batches its
  index build explicitly: `batchSize = 20`, a slice-per-batch loop, and
  `Promise.all` over each slice -- concurrent enough to amortize the
  round trips, capped so one slow page cannot stall an unbounded
  in-flight set. The same file caps fetched bodies at 150 KB and wraps
  requests in a retry helper -- bounding the two axes (size and repeats)
  that unbounded batching ignores.
- **retry-backoff** (`~/dev/src/github.com/WyattAu/retry-backoff/src/config.rs`)
  is the bounded-retry discipline: delay grows as
  `initial * multiplier^attempt` but is capped at `max_delay`, with
  jitter spread over 10 percent so thundering herds de-synchronize. It
  is the "bound the repeats" half of batch safety, extracted into a
  library so call sites cannot forget the cap.

**Quick check.**
:::note[Quick check]

1. (E) Write the per-item cost formula for a batch of size $B$ with fixed cost $F$ and marginal cost $c$, and [state](/glossary/) its limit as $B$ grows.
2. (M) Explain the Nagle-plus-delayed-ACK interaction that serializes small writes, and the socket option that ends it.
3. (M) Compute the per-row cost when a 10 ms commit is amortized over batches of 1, 100, and 10,000 rows with 0.1 ms marginal cost per row, and identify where the curve flattens.
4. (M) An unbounded batch queue meets a burst of a million items. Describe the two failure modes and the structural bound that prevents both.
5. (M) Why does retrying an entire batch after one poisoned record amplify load, and what three properties make retries safe?
6. (H) Derive the average fill delay for size-triggered flush at batch size $B$ and arrival rate $\lambda$, and the comparable quantity for a timeout $T$.
7. (H) A measured curve shows the throughput knee at batch 64; the p99 SLO admits 40 ms and fill delay at 64 is 8 ms. Decide the operating point and defend it.
8. (H) Group commit lets 50 concurrent transactions share one fsync. Explain what durability guarantee each transaction gets and what property the group as a whole trades away.

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 6)</summary>
<div class="wn-spoiler-body">

Slot 3: divide the fixed 10 ms by the batch size, add the 0.1 ms, and compare ratios -- the interesting number is the gap between consecutive doublings.

Slot 6: for size-triggered flushing, sketch arrivals uniform over the fill window and average their waits; for timeout flushing, average over the window itself.

</div>
<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Per item it is $\frac{F}{B} + c$: the fixed cost spread over the batch plus the marginal per-item work. As $B \to \infty$ the first term vanishes and per-item cost converges to the floor $c$ -- beyond that, bigger batches buy nothing.
**2.** Nagle holds a partial segment until the ACK for the previous one arrives; delayed ACK withholds that ACK up to ~40 ms hoping to piggyback it on response data. The two wait on each other, so small write-wait-write patterns crawl at one segment per ACK timeout. `TCP_NODELAY` disables Nagle and restores immediate sends.
**3.** Batch 1: $10 + 0.1 = 10.1$ ms per row. Batch 100: $\frac{10}{100} + 0.1 = 0.2$ ms -- a 50x gain. Batch 10,000: $0.101$ ms -- barely double the floor. The curve has flattened by 100; nearly all of the win was already banked there.
**4.** Memory first: the queue grows without limit until the [process](/glossary/) is starved or killed. Then a mega-batch runs: it holds its transaction or connection for seconds, stalling everything queued behind it and tripping downstream timeouts. The structural fix is a bounded batch and a bounded queue, with overflow shed explicitly.
**5.** The retry re-executes work that already succeeded, so a failing system receives extra load exactly when it can least afford it -- amplification. Safe retries need: idempotent or resumable batches (skip the succeeded prefix), exponential backoff so the system gets room to recover, and a hard attempt ceiling with jitter to [break](/glossary/) synchronization.
**6.** Size-triggered: arrivals in a fill window of length $\frac{B}{\lambda}$ wait uniformly from $0$ to that length, so the mean is $\frac{B}{2\lambda}$. Timeout-triggered: the worst case is $T$ and the mean is roughly $\frac{T}{2}$ -- the timeout converts an unbounded tail into a bounded one.
**7.** Batch 64: it is at the knee, so $F/B$ is spent; fill delay of 8 ms is a fifth of the 40 ms budget, leaving headroom for queueing and retries. Doubling to 128 buys no measurable throughput and doubles fill delay; halving to 32 re-enters the steep fixed-cost region. Operate at 64.
**8.** Each transaction gets the full durability promise: its effects survive crash once the shared fsync completes, because no member is acknowledged before that. What the group trades is per-transaction timing -- commits within one group complete together rather than each at its own instant.

The trap is picking the batch size from a throughput wish: the knee says
where gains stop, but the latency budget -- not the curve's plateau --
sets the ceiling, and a timeout chosen without it converts a throughput
win into a p99 incident.

</div>
</details>
:::

## Cross-References

- [Blocking vs Non-blocking I/O](/performance_engineering/blocking-vs-nonblocking-io/) -- the ring
  that made syscall batching free.
- [Measuring Before Tuning](/performance_engineering/measuring-before-tuning/) -- how to measure
  the throughput-latency curve instead of guessing the knee.
- [The Memory Hierarchy](/performance_engineering/the-memory-hierarchy/) -- the hardware's own
  batching: cache lines and prefetchers.
