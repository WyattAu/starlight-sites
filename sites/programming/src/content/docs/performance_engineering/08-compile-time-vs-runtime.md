---
date: 2026-12-20T00:00:00+00:00
title: "Compile Time vs Runtime: Pay Now or Pay Every Call"
description: "The specialization spectrum -- inlining, monomorphization, const-eval, PGO and LTO -- versus virtual dispatch and runtime flexibility, with the honest costs of each and a measured decision procedure."
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "Programming", "url": "https://programming.wyattau.com"}, {"name": "Performance Engineering", "url": "https://programming.wyattau.com/performance_engineering/"}, {"name": "Compile Time vs Runtime", "url": "https://programming.wyattau.com/performance_engineering/compile-time-vs-runtime/"}]
}
</script>

**The Defect.** Every [runtime](/glossary/) decision is work performed on every
execution: the branch evaluated, the indirect call resolved, the value
fetched, the type tag inspected. Some of that work could have been done
once, before the program ever ran -- if only the [compiler](/glossary/) had known
enough. Compile-time versus runtime is not a [syntax](/glossary/) debate; it is an
accounting question: which costs move out of the per-call ledger into
the one-time ledger, and what does the move itself cost in binary size,
compile minutes, and rigidity?

**The One-Line Reveal.** Knowledge the compiler has at compile time
becomes absent instructions; knowledge it lacks becomes branches, loads,
and indirect calls that repeat the same discovery on every execution.

**History.** The specialization idea is as old as FORTRAN (1957), whose
compiler unrolled loops and propagated constants in an era when every
instruction counted. C++ templates (1988) industrialized it:
monomorphized code so aggressive that the STL's `sort` beats C's `qsort`
largely by inlining the comparator. Rust chose the same model for
generics; Java and C# chose runtime JITs that specialize by observation;
Go kept interfaces dynamic with escape-hatch generics. PGO, matured in
the 2000s and now routine in browsers and operating systems, added the
final twist: let the *profile* decide what deserves specialization.

## 1. The spectrum: knowledge moves work

Place every design on one axis: how much the compiler knows at the call
site.

- **Full knowledge** (constants, concrete types, sized loops): the
  optimizer folds, dead-codes, and vectorizes. The runtime pays zero
  discovery.
- **Partial knowledge** (a trait [object](/glossary/), a runtime-shaped value):
  branches and indirect calls remain, but one machine code copy serves
  all inputs.
- **No knowledge** (config-file-driven behavior, scripting): an
  [interpreter](/glossary/) or reflection layer pays per *access*.

Moving a decision left shrinks the runtime ledger and grows the
one-time ledger: bigger binary, longer build, less flexibility to change
behavior without recompiling. Nothing in this chapter escapes that
conservation law. The craft is spending compile time only where the
runtime ledger is audited most often -- which is why chapter 2 comes
first, not last.

## 2. Inlining: the multiplier, not the saving

Inlining a call saves the call overhead -- a few nanoseconds -- and
everyone who stops the analysis there underestimates it by two orders
of magnitude. Inlining is the *enabler* of the optimizer's whole
cascade, because it merges two optimization scopes into one:

- **[Constant](/glossary/) folding across the boundary.** A call with constant
  arguments becomes a constant result once the body is visible; the
  arithmetic runs at build time, not per call.
- **Dead branch elimination.** With the [argument](/glossary/)'s value known, each
  `if config.enabled` inside the callee collapses; whole code paths
  stop existing in the binary.
- **Vectorization.** A [loop](/glossary/) calling a small [function](/glossary/) per element cannot
  auto-vectorize while the call is opaque; inline the function and the
  SIMD planner sees a flat arithmetic loop it can lay across lanes.
- **Escape analysis and allocation removal.** The callee's [heap](/glossary/)
  allocation becomes visible to the caller's optimizer, which can
  often prove it never escapes and eliminate it.

Virtual dispatch breaks the cascade at its first link: an indirect call
is a black box to the optimizer, so nothing downstream of it -- folding,
dead branches, vectorization -- can happen. The vtable cost is not the
extra indirection; it is the *opacity*.

## 3. Monomorphization and generics vs the vtable

Generics in Rust and C++ are compiled per concrete type: one machine
code copy per instantiation, each with types resolved and call targets
direct. The vtable alternative (trait objects, virtual methods,
[interface](/glossary/) calls) keeps one copy, dispatches through a table of function
pointers, and pays per call: a load of the function pointer, an
indirect branch the predictor must learn, and an optimization wall.

The predictor point deserves honesty. A hot monomorphic call site is a
single target the branch predictor nails after warmup; an indirect call
with a stable receiver [class](/glossary/) is also predicted well in practice. The
*measured* dispatch overhead on a hot, monomorphic-in-practice path is
often small. The inlining wall is the real bill: specialization wins
not because the call was slow but because specialization made
everything *around* the call optimizable. Small generic functions used
in hot loops are the canonical case; a fat middleware component called
once per request is not.

## 4. Constant folding and const evaluation

The end of the spectrum: compute at build time. Table-driven code
becomes literal data (a CRC table, a sine LUT) with no init cost and no
first-call latency; type-level bit layouts are checked by the compiler
rather than asserted by the runtime; whole subcomputations vanish from
the instruction stream. Rust's `const fn` and C++'s `constexpr` move
arbitrary bounded computation into the compiler. The performance effect
is total for the folded part -- zero instructions, zero memory, zero
branch mispredicts -- and the price is compile time and, for large
tables, binary size. It is specialization taken to its limit: not
"fewer instructions," but *none*.

## 5. PGO and LTO: outsourcing the decision to the profile

Two whole-program techniques land where hand specialization is
unreliable:

- **PGO** (profile-guided optimization) instruments or samples a real
  run, then rebuilds using the observed truth: hot functions get inlined
  aggressively, branches are laid out for their taken path, cold paths
  are moved out of line. It specializes the code for *measured*
  behavior, which fixes the classic mistakes -- guessing wrong about
  which branch is hot -- and typically yields high single-digit to
  low double-digit percent on branchy, dispatch-heavy code.
- **LTO** (link-time optimization) removes the compilation-unit wall,
  letting the optimizer inline and prune across crate and library
  boundaries. Cross-module constant propagation and dead-code
  elimination become possible; the price is link time and memory.

Both are "specialize the hot 5%" executed by the toolchain, using
evidence instead of the developer's intuition -- which is exactly what
chapter 2 says the intuition cannot supply.

## 6. The honest trade

Compile-time specialization is not free, and pretending otherwise is
how codebases drown:

- **Binary size.** Every monomorphized instantiation is a full copy. A
  generic over 12 concrete types with 2 KB per instantiation emits
  24 KB where one shared copy would do; multiplied across a large
  generic surface, the binary and its instruction cache footprint
  (chapter 1) grow together.
- **Compile minutes.** Template- and generic-heavy code compiles
  dramatically slower, and incremental rebuilds suffer with it. This
  is a *productivity* cost paid by every developer, every day, in
  exchange for a *runtime* cost paid on a path that might not be hot.
- **Error opacity.** Deep instantiation chains produce error messages
  and [stack](/glossary/) traces that are technically precise and practically
  unreadable.
- **Rigidity.** Dynamic dispatch's one genuine superpower is extension
  without recompilation: plugins, hot-swappable components, and
  heterogeneous collections where the type mix is genuinely unknowable.

## 7. The decision procedure

1. **Measure** (chapter 2): profile before touching anything; a
   baseline beats an opinion.
2. **Identify the hot 5%:** the handful of functions owning the cycles.
   Everything else defaults to the flexible option.
3. **Specialize there:** concrete types, generics, const data, and
   inlining hints go only where the profile says the per-call ledger is
   audited millions of times per second.
4. **Keep the seams dynamic at the edges:** plugin boundaries,
   configuration-driven behavior, and rarely-called paths stay behind
   dynamic dispatch -- cheap because they are cold.
5. **Re-measure:** if the specialization moved no cycles, revert it and
   keep the flexibility.

## 8. In this estate

- **fetch-kit** (`~/dev/src/github.com/WyattAu/fetch-kit/src/lib.rs`)
  specializes the typed hot path: `fetch_with_fallback<T:
  DeserializeOwned>` is generic over the response type, so each `T`
  gets monomorphized decode code with serde's generated parser inlined
  at the call site -- no type tags, no dynamic decode dispatch, per-type
  copies paid once at compile time.
- **fetch-kit** (`~/dev/src/github.com/WyattAu/fetch-kit/src/middleware/chain.rs`)
  draws the seam the other way at the edge: the middleware stack is
  `Arc<[Arc<dyn Middleware>]>` -- deliberate vtable dispatch, because
  middleware is a plugin surface composed at runtime, called a handful
  of times per request, and monomorphizing it would buy nanoseconds
  while charging compile time for every future middleware. One generic
  hot path, one dynamic seam: both decisions in the same crate.
- **uring-kit** (`~/dev/src/github.com/WyattAu/uring-kit/src/token.rs`)
  is const-eval discipline: the 64-bit completion token packs op,
  generation, slot, and aux fields at bit offsets defined as associated
  constants (`OP_BITS`, `SLOT_SHIFT`, ...), with the layout checked by
  the type system -- no runtime parsing, no reflection, and the
  extraction arithmetic folds to shifts and masks. And the sibling
  `buffer.rs` shows the honest refusal: pool size and slot size are
  constructor parameters, not const generics, because the kernel needs
  one registration granularity per pool -- runtime flexibility chosen
  where specialization would buy nothing.

**Quick check.**
:::note[Quick check]

1. (E) Define monomorphization, and contrast its call sites with vtable-dispatched calls in machine code terms.
2. (M) Why does a virtual call disable the optimizer's cascade rather than merely adding an indirection?
3. (M) A generic is instantiated with 12 concrete types at 2 KB of code each. Compute the emitted size versus one shared copy, and name the second-order cache cost.
4. (M) Constant propagation meets a call whose arguments are compile-time constants. Trace what the function body becomes after inlining.
5. (M) What does PGO know that static analysis cannot, and which classic mistakes does it eliminate?
6. (H) A request pipeline calls middleware once per request but its inner data transformation millions of times per second. Design the dispatch [strategy](/glossary/) for each half and justify both.
7. (H) A profiler shows five functions owning 80 percent of cycles. Construct the specialization plan: what gets concrete types and const data, what stays generic or dynamic, and why.
8. (H) Explain why a plugin architecture should keep dynamic dispatch at its boundary even after a profile shows the dispatch is measurable, and what property of plugins makes this rational.

<details class="wn-spoiler">
<summary>Nudges (slots 4 and 6)</summary>
<div class="wn-spoiler-body">

Slot 4: once the body is visible with known arguments, every `if` on them has a known direction -- ask what remains of the function when all branches have resolved.

Slot 6: dispatch frequency is the deciding [variable](/glossary/) -- one call per request and millions per second are not the same problem, so they should not share a mechanism.

</div>
<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Monomorphization emits one specialized copy per concrete type, with call targets resolved to direct addresses at build time. A vtable call loads a function pointer from a table and jumps indirectly through it. The first is a static call the optimizer can see through; the second is opaque.
**2.** The indirect target is unknown at compile time, so the compiler cannot inline the callee -- and inlining is the prerequisite for constant folding, dead-branch elimination, and vectorization across the boundary. The indirection itself is cheap; the lost visibility kills everything downstream.
**3.** $12 \times 2 \text{ KB} = 24$ KB versus one 2 KB copy -- twelvefold. Second order: the larger instruction footprint evicts more of the icache, so even *unused* instantiations tax the hot code's cache residency (chapter 1's principle applied to instructions).
**4.** The arguments' values flow in, each branch on them resolves to a fixed direction, dead paths are deleted, and arithmetic on constants folds -- the body typically reduces to a constant (or nothing), so the call site ends up loading a literal with no function remaining at all.
**5.** PGO knows the *actual* runtime frequencies: which branches are taken, which calls are hot, which functions truly matter. It eliminates the guessing class -- the developer's wrong assumptions about hot paths -- and lays out and inlines code according to measured behavior rather than intuition.
**6.** Middleware: dynamic dispatch behind a trait object -- called roughly once per request, so the vtable cost is noise, while generic monomorphization would charge every future middleware a compile-time tax. Inner transform: full specialization -- concrete types, inlined, const data where possible, because millions of calls per second is where the cascade's wins live.
**7.** The five hot functions get concrete types, aggressive inlining, and hoisted constant data -- the measured ledger justifies compile time and binary size there. Everything else stays generic or dynamic by default. Then re-measure: if cycles did not move, revert and keep the flexibility.
**8.** Plugins exist precisely to be composed, replaced, and extended without recompiling the host -- runtime flexibility is their *product*, not an accident. Monomorphizing against known plugin types would freeze the extension surface at build time and forfeit the property that justified the architecture.

The trap is specializing on principle instead of evidence: a vtable is
cheap when it is cold, and a generic is expensive in compile minutes
even when it is fast -- only the profile can tell you which ledger the
function is actually on, which is why measuring comes before both.

</div>
</details>
:::

## Cross-References

- [Measuring Before Tuning](/performance_engineering/measuring-before-tuning/) -- the profile that
  decides where specialization is earned.
- [The Memory Hierarchy](/performance_engineering/the-memory-hierarchy/) -- why binary size is an
  icache question too.
- [Generic Programming](/templates_and_metaprogramming/1_generic_programming/) -- the language-level
  mechanics of templates and generics in depth.
- [Compile-Time Computation](/templates_and_metaprogramming/3_compile_time_computation/) -- the
  const-eval end of the spectrum, worked through in the templates track.
