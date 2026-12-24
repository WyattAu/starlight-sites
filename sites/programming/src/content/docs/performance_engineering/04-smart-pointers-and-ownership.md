---
date: 2026-12-21T00:00:00+00:00
title: "Smart Pointers and Ownership: Zero-Cost Discipline"
description: "unique_ptr, shared_ptr, weak_ptr and their Rust counterparts -- what each pointer actually costs, RAII and move semantics as ownership transfer, Arc/Mutex contention traps and the classic lifetime bugs, audited against real crate code."
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "Programming", "url": "https://programming.wyattau.com"}, {"name": "Performance Engineering", "url": "https://programming.wyattau.com/performance_engineering/"}, {"name": "Smart Pointers and Ownership", "url": "https://programming.wyattau.com/performance_engineering/smart-pointers-and-ownership/"}]
}
</script>

**The Defect.** Manual memory management fails in three specific ways --
leaks (nobody frees), double-frees (two owners free), and use-after-free
(someone frees while a pointer survives) -- and all three are silent until
they corrupt or crash. Smart pointers are not a convenience layer over this;
they are a *contract language*: each pointer type encodes a different answer
to "who owns this, how many care, and who may keep a non-owning look?" The
performance question is what each contract costs at [runtime](/glossary/), and the answer
spans four orders of magnitude -- from literally zero to a contended atomic
on every access.

**The One-Line Reveal.** Pick the weakest pointer that expresses the truth:
unique for sole ownership, shared only when the count is real, weak for the
edges that must not keep objects alive -- each step up the strength ladder
buys flexibility with an atomic.

**History.** C++98 shipped `auto_ptr`, whose copy-as-move [semantics](/glossary/) broke
containers; Boost introduced the modern trio in the early 2000s, and C++11
standardised `unique_ptr`/`shared_ptr`/`weak_ptr` plus rvalue moves.
Rust, descending from C++ via the mid-2000s research line (region and type
[state](/glossary/) inference), made the same contracts *compile-time*: ownership, moves,
and borrows are checked before the program exists to misbehave, with the
reference-counted types kept as the explicit, opt-in shared form.

## 1. `unique_ptr`: sole ownership at zero cost

`std::unique_ptr<T>` wraps a raw pointer and deletes the [object](/glossary/) in its
destructor. Because it is move-only -- copying is deleted -- the invariant
"exactly one owner" holds statically. The cost is nothing: with the default
deleter the object is the size of a raw pointer, and the generated machine
code is identical to correct manual `new`/`delete` (that identity is the
whole point of "zero-overhead [abstraction](/glossary/)"). A custom deleter stored as a
[function](/glossary/) pointer enlarges it to two words; store the deleter by value or as
a stateless functor to keep it one. Rust's analogue is not a library type
but the language itself: a plain owned `Box<T>` or any by-value `T` carries
the same contract, enforced by the move checker rather than by deleting a
copy constructor.

## 2. `shared_ptr`: the control block and the atomic bill

`std::shared_ptr<T>` adds a **control block** -- two reference counts (strong
and weak) plus type and deleter metadata -- allocated alongside (or with
`make_shared`, inside) the object. Every copy increments the strong count
atomically; every destruction decrements it; when the strong count hits
zero, the object dies, and when the weak count also drains, the control
block dies. That atomicity is the cost: a copy is a contended read-modify-write
on a shared cache line, and $N$ threads copying one `shared_ptr` in a [loop](/glossary/)
serialize on that line exactly as two threads on one counter do -- chapter 1's
false sharing, wearing a smart-pointer costume. `make_shared<T>()` is the
default construction form: one allocation instead of two, and the control
block sits on the same cache line as small objects. Destruction threading
also constrains design: the last owner may be any [thread](/glossary/), so `T`'s
destructor runs wherever that thread is -- a reason GUI and I/O objects
often need explicit teardown instead.

## 3. `weak_ptr`: non-owning edges and the `lock()` race

Two `shared_ptr`s pointing at each other never let either count reach zero:
the cycle leaks. `weak_ptr` observes without incrementing the strong count.
The catch is that between checking existence and using the object, another
thread may destroy it -- the classic check-then-use race. `weak_ptr::lock()`
answers it by atomically promoting the weak handle to a strong one *only if*
the count is still positive, returning either a `shared_ptr` that pins the
object or an empty one. One atomic transition, one linearization point, no
window. Any structure with parent/child or back-pointers -- caches, graphs,
[observer](/glossary/) lists -- wants owning pointers in one direction and weak in the
other.

## 4. RAII and move semantics: the discipline underneath

The mechanism beneath all of it is **RAII**: tie every resource --
memory, file descriptors, locks, sockets -- to an object's destructor, and
let scoping do the cleanup. Control flow becomes irrelevant: returns,
early exits, exceptions, all funnel through destruction. **Move semantics**
are ownership transfer in the type system: a move hands the pointer from
source to destination and empties the source, which is why `unique_ptr`
can be cheaply "copied" -- moving is a pointer copy plus a null-out, and
the type system forbids reading the emptied source. Rust generalises this:
every non-`Copy` value moves, so ownership transfer is not a smart-pointer
feature but the default behaviour of assignment. (The full treatment of
value categories and moves lives in the resource management part.)

## 5. Rust: the same contracts, checked earlier

The mapping is close to literal:

<div class="table-wrap">

| C++ | Rust | Contract | Runtime cost |
| --- | --- | --- | --- |
| `unique_ptr<T>` | `Box<T>` / owned `T` | sole owner | none |
| `shared_ptr<T>` | `Rc<T>` / `Arc<T>` | counted shared | atomic inc/dec (`Arc`) |
| `weak_ptr<T>` | `Weak<T>` | non-owning edge | `upgrade()` promotion |
| `T&` / `T*` | `&T` / `&mut T` | borrow, no ownership | none (checked at compile time) |

</div>

The difference is *when* the contract is enforced. C++ trusts the
programmer to reach for the right pointer; Rust's borrow checker proves at
compile time that every `&` borrow is dominated by an owner and that no
`&mut` aliasing exists. Sharing plus mutation -- legal and common in C++ --
requires the runtime to step in: `Rc<T>` is single-threaded only, `Arc<T>`
is the atomic-counted version, and mutation through a shared handle needs
interior mutability: `Cell`/`RefCell` (single-threaded, checked dynamically)
or `Mutex`/`RwLock` (thread-safe, checked by the kernel-assisted [lock](/glossary/)). The
compile-time form is faster where it applies; the runtime forms are where
the performance traps live.

## 6. `Arc<Mutex<T>>`: costs and the contention trap

An `Arc` clone is one atomic increment; a drop is one decrement -- cheap
uncontended, and a serialization point contended. A `Mutex` lock/unlock
pair is two atomics when uncontended and a futex syscall when a thread
actually waits. So the compound handle `Arc<Mutex<T>>`, the workhorse of
Rust server code, carries three cost centres: the count line, the lock
word, and the payload access they guard. The traps:

- **Contention.** One `Mutex` over a hot shared map turns $N$ cores into a
  [queue](/glossary/). The fixes are structural: `RwLock` when reads dominate (many
  concurrent readers, exclusive writers), sharding the map so each core
  locks a partition, or replacing the lock with per-thread structures plus
  an atomic for the aggregate -- the atomics chapter's subject.
- **Lock [scope](/glossary/) dragging.** The guard lives until end of scope, so an
  innocent-looking `let g = m.lock().unwrap();` followed by I/O holds the
  lock across a disk or network round-trip -- microseconds of work
  protecting a lock hold of milliseconds. Tighten the scope: clone or copy
  what is needed, drop the guard, then do the I/O. Rust makes the bug
  *visible* (`_g` or explicit `drop(g)` marks it) without making it
  impossible.
- **[Deadlock](/glossary/) by re-entry and ordering.** `std::mutex` is non-recursive:
  locking it twice on one thread is undefined behaviour, so a [method](/glossary/) that
  locks and then calls a helper that locks again hangs (in Rust,
  `parking_lot` or `std` sync re-entry deadlocks rather than corrupts).
  The other classic is inconsistent ordering: thread A takes lock 1 then
  lock 2 while B takes them reversed. The escape set is the same in both
  languages: restructure so the helper takes the guard as a [parameter](/glossary/), use
  a recursive mutex only with shame, or impose a global acquisition order.

## 7. The bugs this design prevents

The point of paying for any of this is the bug list it deletes:
use-after-free (a borrow cannot outlive its owner; a `weak_ptr::lock`
cannot [return](/glossary/) a dangling strong pointer), double-free (counts and moves
make two owners unrepresentable), iterator invalidation (Rust forbids
mutating a collection mid-iteration through another borrow), and data
races (shared `&mut` is unrepresentable; `Send`/`Sync` bound the
thread-transfer cases). These are not style wins -- each of them is the
kind of bug that ships as a heisenbug and costs weeks, which is why the
discipline is worth its (usually zero) price.

## 8. In this estate

- **clawdius** (`~/dev/src/github.com/WyattAu/clawdius/crates/clawdius-core/src/agentic/task_queue.rs`)
  holds its backend handle as `conn: Arc<Mutex<Connection>>` and takes
  `self.conn.lock().await` at each call site -- the compound pattern this
  chapter prices. Note the async shape: the guard is held across `.await`
  points, so scope discipline is not just a throughput question but a
  correctness one, since holding a std-based mutex guard across a yield can
  stall the whole executor.
- **clawdius** (`~/dev/src/github.com/WyattAu/clawdius/crates/clawdius-core/src/llm/cache.rs`)
  picks the read-heavy tool: `entries: RwLock<HashMap<LlmCacheKey,
  LlmCacheEntry>>`, plus explicit poisoned-lock recovery at both the read
  and write paths -- the RAII release path is exactly what makes poisoning
  detectable rather than silently catastrophic.
- **uring-kit** (`~/dev/src/github.com/WyattAu/uring-kit/src/relay.rs`)
  shows the endgame: its SPSC ring needs shared access between producer and
  consumer with no counter at all -- ownership of *slots* transfers through
  an atomically-managed sequence protocol, and the `unsafe impl Send/Sync`
  blocks document in comments precisely why the transfer is sound. When a
  lock would guard nothing but a queue index, the pointer layer can be
  skipped entirely -- at the price of a proof obligation.

**Quick check.**
:::note[Quick check]

1. (E) Pair each C++ pointer type with its Rust counterpart, and for the pair `shared_ptr`/`Arc` state precisely which operation carries the atomic.
2. (E) Justify the zero-overhead claim for `unique_ptr` from the generated code: what does its destructor compile to for a [stack](/glossary/) object, and what makes the move a pointer copy?
3. (M) A [tree](/glossary/) of nodes stores `shared_ptr` links from child to parent and parent to child. Walk the leak to its mechanism, place the one-pointer fix, and justify the placement by direction of dependence.
4. (M) Eight threads each clone one `Arc<T>` per loop iteration to call a method. Identify the line every clone touches, predict the scaling behaviour, and propose the restructure that removes the traffic.
5. (M) A method takes a `Mutex` guard, then calls a helper on the same object that also locks. Diagnose the hang for both `std::mutex` and a recursive mutex, and rank the three standard escapes.
6. (H) Between `w.expired()` returning false and dereferencing via a saved `shared_ptr`, another thread destroys the object -- show the interleaving that breaks test-then-use, and prove `lock()` closes the window in one step.
7. (H) Rework slot 4 so the eight threads share *read* access with no per-call counting at all, and pay the price the redesign introduces: name it and bound it.
8. (H) Choose the structure for a connection registry keyed by id, with frequent lookups, rare inserts/removes on disconnect, and readers on many cores: compare a single `Mutex<HashMap>`, an `RwLock<HashMap>`, and shard-per-core on contention, tail latency, and code risk.

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 8)</summary>
<div class="wn-spoiler-body">

Slot 3: counts only fall when owners die -- ask which direction of the cycle keeps a live strong handle to its own ancestor, and which direction merely observes.

Slot 8: the readers/writers ratio and the key distribution decide it -- estimate the contention at 32 cores for each candidate before letting readability make the final call.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** `unique_ptr` pairs with `Box`/owned values, `shared_ptr` with `Rc`/`Arc`, `weak_ptr` with `Weak`, and raw references with borrows. In the counted pair the atomic sits in the copy and the destruction: an `Arc` clone increments the strong count with a read-modify-write, and the last drop decrements it -- never the payload access, which is plain code once a handle exists.
**2.** For a stack object the destructor is one conditional call to `operator delete` -- the same instruction sequence hand-written management would emit -- and the pointer itself lives in one word with the default deleter. The move is a copy of that word plus nulling of the source, which is why transferring ownership costs no more than copying a pointer, and why containers can hold it efficiently.
**3.** Each node is kept alive by its children's strong handles while the parents' handles keep the children alive: the strong counts in the cycle never drain, so destructors never run, so the whole component leaks. The fix is a `weak_ptr` on the child-to-parent edge -- ownership flows parent down, observation flows child up -- because a back-pointer is an observation, not a claim on lifetime.
**4.** Every clone and every drop touches the same strong-count word on one cache line, so eight cores take turns invalidating each other's copy of that line: throughput falls as core count rises, the signature of false sharing. The restructure is to stop sharing by value -- pass `&T`/borrowed access to the read the method performs, or hand each thread its own handle once, outside the loop.
**5.** With `std::mutex` the second lock on the same thread is undefined behaviour that in practice hangs; with a recursive mutex it succeeds but hides that the invariant was unprotected between the two acquisitions. Ranked escapes: pass the already-held guard into the helper (best -- the lock scope stays explicit), split the helper into locked and unlocked halves (common in real codebases), recursive mutex (last resort -- it converts a design error into a latent one).
**6.** Interleaving: A calls `expired()` (false), B (the last owner) drops its handle and destroys the object, A then uses its stale assumption -- a dangling reference with no diagnostics. `lock()` performs the existence check and the strong-count increment as one atomic transition: either it succeeds and the object is now pinned against destruction, or it fails and returns empty -- no intermediate state exists to observe.
**7.** Hand each thread one borrowed view (`&T`/`&Arc<T>` passed by reference) or use `Arc::get_mut`-style ownership at setup: no count traffic occurs per call because no handle is created. The price is lifetime plumbing -- the owner must provably outlive every reader, so the borrow checker (or in C++, a dangling-pointer audit) now carries the safety [argument](/glossary/), and spawning threads that outlive the owner becomes a design error rather than a runtime bug.
**8.** The single mutex serialises every lookup at 32 cores: cheapest code, worst tails. `RwLock` lets the frequent readers overlap, but its own state word still bounces between cores, and a writer starves tails periodically. Shard-per-core (or shard-by-key-hash) removes shared words entirely: best tails and scaling, paid for in code risk -- cross-shard iteration and rebalancing are now real bugs to review. With rare writes and hot reads, sharding wins despite the complexity; with a small registry, the `RwLock` simplicity may be the honest choice.

The trap is reaching for `Arc<Mutex<T>>` as the default sharing tool: the tempting move is to wrap every hot structure in one big lock and move on, when the lock's real cost appears only under contention -- and the structural fixes (borrow instead of clone, `RwLock` for read-heavy, shard for scale) are cheaper than any tuning of the lock itself.

</div>
</details>
:::

## Cross-References

- [Ownership and RAII](/resource_management/1_ownership_and_raii/) -- the full treatment of RAII,
  deleter customisation, and the C++ ownership idioms this chapter prices.
- [Heap Memory and Allocators](/performance_engineering/heap-memory-and-allocators/) -- who
  frees, and at what cost: the allocation side of every pointer in the table.
- [Atomics and Memory Ordering](/performance_engineering/atomics-and-memory-ordering/) -- the
  atomic instructions inside every `Arc` clone and lock acquisition, explained from the metal.
