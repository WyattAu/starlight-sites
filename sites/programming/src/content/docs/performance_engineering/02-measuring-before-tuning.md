---
date: 2026-12-20T00:00:00+00:00
title: "Measuring Before Tuning"
description: "perf counters, flamegraphs, and benchmark methodology -- the measurement discipline that decides where tuning effort goes, with the measurement patterns from a real code estate."
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "Programming", "url": "https://programming.wyattau.com"}, {"name": "Performance Engineering", "url": "https://programming.wyattau.com/performance_engineering/"}, {"name": "Measuring Before Tuning", "url": "https://programming.wyattau.com/performance_engineering/measuring-before-tuning/"}]
}
</script>

**The Defect.** Performance work fails in a predictable way: a developer reads
about a technique (a cache-friendly layout, a clever [lock](/glossary/), a batched write),
applies it to the wrong place, measures nothing, and ships a change that is
slower. Tuning without measurement is not optimisation -- it is superstition
with a build system. This chapter is the measurement discipline that every
later chapter assumes.

**The One-Line Reveal.** Measure the thing you intend to change, prove it is
the bottleneck, change only that, and measure again -- the proof you skipped is
the regression you shipped.

**History.** The tools are older than most engineers realise: Rick Basher's
`gprof` shipped with BSD in 1982, Brendan Gregg's flamegraph [method](/glossary/) (2011)
turned profiling output into a picture that executives can read, and `perf`
consolidated hardware-counter access into one tool with the Linux 2.6.31
kernel (2009). What changed recently is [scope](/glossary/): continuous profilers now run
in production at low overhead, so the measurement pyramid's top layer -- real
traffic -- is [finally](/glossary/) observable everywhere.

## 1. The measurement pyramid

Three layers, each answering a different question:

1. **Production telemetry** -- is the system slow *right now*, for real users?
   Metrics, traces, and SLO burn rates answer "where does the time go" at the
   service level. They find the *endpoint* that is slow, not the line.
2. **Profile-guided profiling** -- within that endpoint, which [function](/glossary/) eats
   the time? A profiler attached to a representative workload answers it.
3. **Microbenchmarks** -- does the specific fix make that specific operation
   faster? The narrowest, most controlled, most misleading if used alone.

The pyramid's rule: always start at the top. Microbenchmarks chosen without a
production signal optimise code nobody executes.

## 2. perf stat: the five counters

`perf stat ./binary` reports hardware counters that turn "slow" into a
diagnosis. Five matter first:

<div class="table-wrap">

| Counter | Question it answers |
| --- | --- |
| `instructions` | how much actual work ran |
| `cycles` | how long it took |
| IPC (`ins/cycle`) | is the CPU stalled or computing? |
| `branch-misses` | are unpredictable branches killing the pipeline? |
| `cache-misses` | is the working set falling out of the cache? |

</div>

The diagnostic logic: **high IPC** means the CPU is computing -- the cost is
algorithmic, so optimise the [algorithm](/glossary/). **Low IPC** means stalls -- and the
miss counters say which kind. Branch-misses dominate in unpredictable-branch
workloads (parsers, sort comparators); cache-misses dominate in memory-bound
workloads ([graph](/glossary/) walks, pointer chasing). Chapter 1's hierarchy tells you what
each kind of stall costs; the counters tell you which one you are paying.

A concrete signature: 60% of theoretical IPC, branch-misses above ~1% of
instructions, low cache-misses -- the fix is branch reduction (a lookup table,
a branchless form), not a data-layout change.

## 3. Flamegraphs: width is time

A flamegraph is an aggregate [stack](/glossary/) trace: every sample lands in a frame,
frames stack, and **width is the proportion of samples**. Reading it has two
rules. First, read bottom-up for call depth but judge by width -- a wide
shallow frame is the hot function. Second, look for the towers: deep identical
stacks repeated across the graph mean one caller dominates.

The `diff`-flamegraph variant compares before and after: blue regions shrank,
red grew. It is the honest picture of what a change actually did -- which is
why it belongs in the commit message of any perf-sensitive change.

## 4. Microbenchmark pitfalls

The microbenchmark is the most misused tool in the discipline. Its failure
modes:

- **Dead-code elimination**: the [compiler](/glossary/) deletes the work you are timing
  because the result is unused. Consume every result (sum into a sink, print
  conditionally on a flag).
- **Frequency scaling**: the CPU boosts on the first iterations and settles
  later -- run enough iterations to reach steady [state](/glossary/), and pin frequency when
  comparing.
- **Warmup**: caches, branch predictors, and allocators all train; discard the
  first runs.
- **Measurement noise floor**: anything under ~10 ns per iteration needs
  millions of iterations and a robust statistic (median of many runs, not the
  fastest).
- **The wrong input distribution**: benchmarking sort on sorted input measures
  the best case, not your workload.

The discipline that works: measure the production-shaped input, at production
scale, with the production call pattern -- then trust only a repeated,
variance-checked result.

## 5. The estate's measurement patterns

- **clawdius** (`~/dev/src/github.com/WyattAu/clawdius/src/`) -- the evolution
  [loop](/glossary/) runs candidate solutions through evaluator sandboxes and promotes only
  measured improvements: the microbenchmark discipline applied to code
  synthesis, with the evaluator as the single source of truth.
- **metrics-kit** (`~/dev/src/github.com/WyattAu/metrics-kit/src/`) and
  **telemetry-kit** (`~/dev/src/github.com/WyattAu/telemetry-kit/src/`) -- the
  production layer: what gets captured, named, and alerted on, so the pyramid's
  top layer has data before anyone opens a profiler.
- The **CI gates themselves** -- this site's build matrix and the coverage
  ratchet -- are the meta-example: the ratchet never lowers a threshold, which
  is the benchmarking rule "never regress the measured number" applied to
  engineering [process](/glossary/).

**Quick check.**
:::note[Quick check]

1. (E) Name the three layers of the measurement pyramid and the question each answers.
2. (E) What does IPC measure, and what are the two diagnoses its value suggests?
3. (M) A workload shows high IPC, elevated branch-misses, and low cache-misses. Which [class](/glossary/) of fix applies, and give two concrete examples.
4. (M) Why does a flamegraph's width represent time rather than call depth, and what does a repeated deep tower indicate?
5. (M) Give three microbenchmark pitfalls and the specific defence against each.
6. (H) A service's p95 regressed 15% after a dependency upgrade, but the microbenchmark of the suspected function is unchanged. Design the investigation.
7. (H) Explain why the median of many benchmark runs is more trustworthy than the fastest run, and what the fastest run actually measures.
8. (H) The ratchet pattern "a measured number may only rise" is applied to coverage here. Argue where it applies to performance budgets and where it fails.

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 6)</summary>
<div class="wn-spoiler-body">

Slot 3: the counter signature names the stall type -- match each stall type to the layer of chapter 1 that fixes it.

Slot 6: the pyramid says start at the top -- what does the production layer tell you that the microbenchmark cannot, and what does the regression's shape rule out?

</div>
<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Production telemetry answers "is the system slow now, for real users"; profile-guided profiling answers "which function eats the time"; microbenchmarks answer "does this specific fix work". The rule is to start at the top, because a microbenchmark chosen without a production signal optimises code nobody executes.
**2.** IPC is instructions retired per cycle -- how much of each cycle spent doing actual work. High IPC means the CPU computes and the cost is algorithmic; low IPC means the CPU stalls, and the miss counters then name the stall's source.
**3.** The fix class is branch reduction: replace the unpredictable branches with data-driven forms. Two concrete examples are a lookup table keyed by the condition and a branchless arithmetic form that selects without a jump.
**4.** The flamegraph aggregates samples, so a frame's width is the proportion of samples inside it -- time, not depth. A repeated deep tower means one caller dominates the profile end to end, which is where tuning effort pays.
**5.** Dead-code elimination is defeated by consuming every computed result; frequency scaling is defeated by reaching steady state and pinning frequency when comparing; the wrong input distribution is defeated by benchmarking the production shape, scale, and call pattern.
**6.** Start at the pyramid's top: check whether the regression is visible in production telemetry and in which endpoint. Then profile the affected path at the same shape and scale, diff against the pre-upgrade profile, and only microbenchmark the function the diff actually indicts.
**7.** The median of many runs is robust to outliers; the fastest run measures the luckiest cache, branch-predictor, and scheduling state coinciding -- a condition the production system will not sustain. The median estimates the distribution you will actually serve.
**8.** It applies wherever the number is a floor you control fully -- coverage, cache-hit rates, error budgets. It fails where the measured quantity depends on inputs you do not control, such as traffic shape: a performance budget measured on yesterday's workload cannot survive a new workload without being re-based.

The trap is measuring the change instead of the workload: a microbenchmark of
the modified function proves the function changed, not that the system got
faster -- measure at the layer the user actually feels before
shipping anything.

</div>
</details>
:::

## Cross-References

- [The Memory Hierarchy](/performance_engineering/the-memory-hierarchy/) -- the hardware model
  behind the counters.
- [Blocking vs Non-blocking I/O](/performance_engineering/blocking-vs-nonblocking-io/) -- the first
  place a measured stall becomes an architecture decision.
