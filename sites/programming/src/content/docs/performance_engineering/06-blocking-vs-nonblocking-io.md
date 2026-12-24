---
date: 2026-12-20T00:00:00+00:00
title: "Blocking vs Non-blocking I/O: Who Waits, and Where"
description: "What a blocking read really costs, why threads stopped scaling, readiness vs completion models, and the io_uring deep dive -- the I/O chapter with a completion-based engine as the working case study."
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "Programming", "url": "https://programming.wyattau.com"}, {"name": "Performance Engineering", "url": "https://programming.wyattau.com/performance_engineering/"}, {"name": "Blocking vs Non-blocking I/O", "url": "https://programming.wyattau.com/performance_engineering/blocking-vs-nonblocking-io/"}]
}
</script>

**The Defect.** Programmers treat "read from a socket" as a single step. It is
not. Between the call and the data there can sit a syscall transition, a
scheduler decision, a [thread](/glossary/) park, a wakeup, and a second context switch --
microseconds of machinery per operation, none of it visible in source code.
At low [concurrency](/glossary/) this machinery is free. At ten thousand connections it is
the whole cost model, and the difference between architectures that hold and
architectures that melt. This chapter makes the waiting explicit: who waits,
where, and what each model charges for it.

**The One-Line Reveal.** Blocking and non-blocking I/O do not differ in how
fast they move bytes; they differ in what the thread does while the bytes are
moving -- sleep, spin, or run someone else's work.

**History.** Dan Kegel's "C10K problem" page (1999) gave the scaling wall its
name: servers choked near ten thousand simultaneous connections, not because
hardware lacked capacity but because thread-per-connection spent its budget
on stacks and context switches. epoll arrived in Linux 2.5.44 (2002),
readiness-based. io_uring landed in Linux 5.1 (2019) and changed the model
itself: completion-based, ring-coupled, and able to submit and reap thousands
of operations per syscall -- or per zero syscalls, under SQPOLL.

## 1. What a blocking read actually costs

Call `read(2)` on a socket with no data queued. The costs, in order:

1. **Syscall entry.** The [argument](/glossary/) marshalling, the mode switch to kernel,
   the [return](/glossary/). Roughly a few hundred nanoseconds to a microsecond even when
   the data is already there -- chapter 2's `strace`-visible overhead.
2. **The park.** The kernel finds the socket buffer empty, marks the task
   sleepable, and unschedules it. The thread costs nothing while parked --
   that part is genuinely cheap -- but the *transition* in and out is not.
3. **Two context switches per wakeup.** When data arrives, an interrupt
   wakes the thread and the scheduler picks it: one switch to leave,
   one to come back, each a microsecond-scale affair with cache and TLB
   damage attached. A server doing one million reads per second can spend
   entire cores just parking and waking.

The trap people fall into is estimating blocking I/O by the syscall's
fast-path latency. The fast path is not the model's cost. The model's cost is
the pair of context switches plus the scheduling latency paid on *every*
operation that waits -- and at high concurrency, also the memory bill below.

## 2. The C10K lesson: why threads stopped scaling

Thread-per-connection is the most natural architecture in the world, and at
one hundred connections it is unbeatable. Scale it to ten thousand:

- **[Stack](/glossary/) memory.** Linux defaults allow an 8 MiB stack per thread. Even
  touched-on-demand, ten thousand threads commit real memory:
  $10{,}000 \times 8 \text{ MiB} = 78$ GiB of *address space*, and the
  touched pages of it are physical. Idle connections are the killer: the
  model pays per *connection*, but the machine can only afford per *active*
  connection.
- **Scheduling pressure.** Ten thousand runnable or sleeping threads mean
  the scheduler's wake-one path runs constantly. Context switches are not
  free, and the cache pollution each switch leaves behind taxes every
  other thread (chapter 1's locality principle, applied to control [state](/glossary/)).
- **Kernel [object](/glossary/) limits.** fd limits, thread limits, and per-thread kernel
  structures all scale with the thread count, so the ceiling arrives from
  several directions at once.

The lesson was not "threads are slow." It was: a thread is a *scheduling
unit*, and when the ratio of idle to active connections is a thousand to
one, paying a scheduling unit per connection amortizes terribly. The fix
decouples concurrency from scheduling: fewer threads, each multiplexing
many connections.

## 3. Non-blocking I/O: readiness vs completion

Set `O_NONBLOCK` on the descriptor and `read` stops sleeping: with no data
it returns `-EAGAIN` immediately. That converts "wait" into "ask again," and
the *demultiplexer* tells you when asking is worthwhile. Two families:

- **Readiness model (epoll, kqueue, poll).** You register descriptors and
  the kernel reports *"this one is ready"* -- then you perform the actual
  `read` yourself, as a second syscall, possibly racing other events and
  handling partial reads. The kernel told you *when*; your code does
  *what*.
- **Completion model (io_uring).** You submit the operation itself --
  "read 4096 bytes into this buffer" -- and the kernel reports *"done, here
  are your 4096 bytes"* when it finishes. Asking and doing are one step.
  The event is the *result*, not the *opportunity*.

Readiness models carry a subtle cost: the ready-check and the operation are
two syscalls per event, and level-triggered loops re-report the same
descriptor until drained. Completion models collapse the pair and, because
the kernel knows the full operation (not just the readiness bit), it can
batch, reorder, and chain them. That difference is the entire value
proposition of io_uring, and the reason the deep dive below spends its
length there.

## 4. async/await: compiler-managed state machines

`async/await` [syntax](/glossary/) compiles each asynchronous [function](/glossary/) into a state
machine. Every `.await` is a potential suspension point: the [compiler](/glossary/)
partitions the function's locals across the states, and the machine's
stored state is exactly the locals live across the await. Three properties
matter for performance:

- **State size = maximum live locals.** The machine holds one copy of the
  largest cross-await live set, not the whole stack frame. A well-factored
  function yields a small machine; a function that holds a 4 KiB buffer
  across an await yields a 4 KiB state. Buffers across awaits are why
  pooled buffers (below) pair so well with async code.
- **Zero-cost suspension.** Suspending is storing a state, not parking an
  OS thread: nanoseconds, no syscall, no scheduler. The executor polls a
  ready [queue](/glossary/) of state machines with a small [thread pool](/glossary/) -- many logical
  tasks, few physical threads. This is the C10K fix expressed in language
  [semantics](/glossary/).
- **Blocking is betrayal.** The model works only if tasks yield. One
  blocking call in a task parks the whole worker thread and stalls every
  task sharing it -- the classic "one sync DNS lookup killed my latency"
  incident. The discipline is the cost of the model.

Blocking code, viewed through this lens, is a state machine stored *in the
kernel* as a parked thread. Async moves that state to user space, where it
is smaller and cheaper to switch.

## 5. When blocking is fine: the honest cost table

This track is performance engineering, not aesthetic puritanism. Blocking
I/O is the correct choice in a large share of real programs, and the honest
comparison says so:

<div class="table-wrap">

| Scenario | Blocking verdict | Why |
| --- | --- | --- |
| One connection, sequential requests | wins outright | no multiplexing needed; simplest possible code |
| Thread-per-connection, under ~1K connections | fine | stacks and switches affordable; clarity wins |
| CLI tools, batch jobs, scripts | wins outright | concurrency is zero; async adds nothing but states |
| Ten thousand mostly-idle connections | loses badly | pays per connection; multiplex instead |
| Mixed hot/cold connections at scale | needs care | multiplex the hot set; keep the cold on threads if you must |

</div>

The simplicity dividend is real and enormous: blocking code has no state
machines to reason about, no executor, no cancellation semantics, and
errors propagate by [return value](/glossary/). Chapter 2's rule applies unchanged --
measure the concurrency first. If the measured concurrency is one, the
non-blocking machinery is pure overhead wearing a fashionable syntax.

## 6. The io_uring deep dive

io_uring is two ring buffers over shared memory between user space and the
kernel:

- **The submission queue (SQ).** User space writes operation descriptors
  (SQEs) -- opcode, fd, buffer pointer, length, user_data token -- as plain
  memory writes. Submitting is a store, not a syscall; `io_uring_enter`
  flushes many SQEs per call, and with the SQPOLL flag a kernel thread
  drains the ring continuously, making submission literally syscall-free.
- **The completion queue (CQ).** The kernel writes completion events
  (CQEs) -- the submitted `user_data` echoed back plus the result code --
  back into shared memory. The application reaps them in a batch, with no
  per-event call.

Three further mechanisms change the calculus:

- **Registered (pinned) buffers.** `IORING_REGISTER_BUFFERS` maps a fixed
  pool once; subsequent reads and writes reference slots by index. The
  per-operation address mapping disappears, and the kernel can use
  zero-copy paths against known pages. The application-level invariant is
  *stable addresses*: the pool must never move a slot after registration,
  and a slot stays owned by one in-flight operation until its completion.
- **Chained operations.** `IOSQE_IO_LINK` sequences operations so the
  next runs when the prior completes -- read-then-write with no
  re-submission and no userspace round trip between them. A [proxy](/glossary/) relay
  becomes one chain, not a [loop](/glossary/) of events.
- **Multishot operations.** One submission yields completions repeatedly
  (a poll that fires on every readiness, an accept that yields every
  incoming connection) until cancelled or armed once per discipline you
  choose. Fewer submissions, less per-connection kernel churn.

Why this changes the batching calculus (chapter 7's subject): when an
operation costs a syscall pair, batching N operations saves N-1 syscalls
but complicates the code. When an operation costs a memory write into a
ring, queuing one hundred of them and flushing once is the *natural*
pattern -- the ring is a batching surface by construction.

## 7. In this estate

- **uring-kit** (`~/dev/src/github.com/WyattAu/uring-kit/src/engine.rs`)
  defines the completion seam as the `Engine` trait: every operation
  (`read`, `write`, `connect`, `accept`, `close`, `splice_pump`) returns
  `Poll::Done(u32)` or `Poll::Pending`, with completions delivered as
  `Cqe { token, result }` from `poll`. The dispatch pattern is the
  chapter in miniature: submit with tokens, drive the ring, match CQEs by
  token, re-arm persistent state -- and `accept` keeps exactly one
  outstanding SQE per listener, because unbounded re-arming accumulates
  SQEs and exhausts the submission queue.
- **uring-kit** (`~/dev/src/github.com/WyattAu/uring-kit/src/buffer.rs`)
  is the registered-buffer pool: `BufferPool` pre-allocates fixed slots
  with *stable addresses*, so the hot path never calls an allocator and
  the kernel writes received bytes directly into a slot. Pool exhaustion
  is deliberate backpressure -- `take` returning `None` means "stop
  reading, TCP will do the rest." Note the 64-bit `Token` (in
  `token.rs`): op, generation, and slot packed into one `user_data` word,
  with the generation guarding stale completions for reused slots.
- **uring-kit** (`~/dev/src/github.com/WyattAu/uring-kit/src/net.rs`)
  shows the socket-setup half: `SO_REUSEPORT` listeners so each worker
  binds the same address for share-nothing per-core accept,
  `set_nodelay` (request latency over Nagle -- chapter 7 returns to
  this), and aggressive keepalive so dead peers surface in seconds. The
  supporting cast in `uring.rs` queues SQEs without a syscall and lets
  `poll` batch the submit -- or leaves it to the SQPOLL kernel thread
  entirely.

**Quick check.**
:::note[Quick check]

1. (M) Trace the path between a `read()` call on an empty socket and the calling thread running again, counting the context switches.
2. (E) Distinguish a readiness model from a completion model, and place epoll and io_uring on the correct sides.
3. (M) Compute the memory committed by 10,000 threads with 8 MiB stacks versus 10,000 sessions holding one 4 KiB buffer and one 8-byte token each.
4. (M) Why did thread-per-connection survive at a hundred connections but collapse near ten thousand, when per-request CPU cost was unchanged?
5. (H) An epoll server drains readiness with one `read` per event. Explain the per-event syscall count and how a completion model reduces it.
6. (H) A service holds a 16 KiB request buffer across every `await`. What does this do to task state size, and name the structural fix.
7. (H) Design the accept path for a 32-core share-nothing server: the socket option per listener, and why one outstanding accept SQE per listener beats unbounded re-arming.
8. (H) Registered buffers demand an invariant from the pool owning the slots. State the invariant and what breaks if a slot's address changes.

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 7)</summary>
<div class="wn-spoiler-body">

Slot 3: convert everything to one unit first -- a 4 KiB buffer against an 8 MiB stack is a factor of two thousand per connection.

Slot 7: think about what the submission queue holds while accepts are arriving faster than they complete, and what a kernel-side per-worker queue does to thundering herds.

</div>
<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Syscall entry first, then the kernel finds the buffer empty and unschedules the thread (a park); when data arrives an interrupt wakes it and the scheduler picks it. Two context switches in total, each at microsecond scale with cache and TLB pollution attached.
**2.** Readiness means the kernel announces an fd *can* do work and the program then issues the operation itself as a further syscall; completion means the program submitted the operation and the kernel reports the finished result. epoll is readiness; io_uring is completion.
**3.** Threads: $10{,}000 \times 8 \text{ MiB} \approx 78$ GiB of address space. Sessions: $10{,}000 \times (4096 + 8)$ bytes $\approx 41$ MB. Three orders of magnitude apart -- the reason per-connection scheduling units stop scaling.
**4.** The CPU per request never changed; the *idle* connections changed. Thread-per-connection pays a stack and scheduler presence per connection regardless of activity, so a thousand-to-one idle ratio makes the memory and switching bill dominate the useful work.
**5.** Two syscalls per event: one notification, one performing the read -- and level-triggered epoll repeats the notification until the buffer is drained. A completion model merges them into one submitted operation whose CQE carries the result, so the pair collapses to a single ring round trip.
**6.** The buffer lives in the state machine, so every task of that type carries roughly 16 KiB of stored state instead of nanoseconds-scale locals. The structural fix is pooling: acquire a buffer from a fixed pool for the operation's lifetime and return it before the await ends.
**7.** One `SO_REUSEPORT` listener per worker, each bound to the same address, so the kernel hashes incoming connections across per-core accept queues. Keep exactly one outstanding accept per listener: extra re-arms pile up as SQEs and can exhaust the submission queue under a connection storm.
**8.** Stable addresses: a slot registered with the kernel must keep its address and stay owned by one in-flight operation until its completion is consumed. A moved or early-reused slot makes the kernel read or write memory the program believes is elsewhere -- silent corruption or data routed to the wrong session.

The trap is pricing the model by syscall fast-path latency: the fast path
is not the cost. The cost is the park-wake pair per waiting operation plus
the per-connection memory, which is exactly what ten thousand idle
connections turn from noise into architecture.

</div>
</details>
:::

## Cross-References

- [Measuring Before Tuning](/performance_engineering/measuring-before-tuning/) -- measure the
  concurrency and the syscall profile before choosing a model.
- [Batching](/performance_engineering/batching/) -- why rings make batching the natural pattern.
- [Concurrency](/concurrency/) -- the scheduling and state-machine machinery under async/await.
