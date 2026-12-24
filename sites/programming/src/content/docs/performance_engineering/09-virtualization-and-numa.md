---
date: 2026-12-21T00:00:00+00:00
title: "Virtualization and NUMA: The Tax Before the Tuning"
description: "What VMs and containers actually cost, the paravirt escape hatches, NUMA nodes and the first-touch rule -- the chapter where the machine you rented stops pretending to be the machine you tuned, with the fleet's own virtualization boundary as the case study."
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "Programming", "url": "https://programming.wyattau.com"}, {"name": "Performance Engineering", "url": "https://programming.wyattau.com/performance_engineering/"}, {"name": "Virtualization and NUMA", "url": "https://programming.wyattau.com/performance_engineering/virtualization-and-numa/"}]
}
</script>

**The Defect.** Performance advice is written for bare metal, but almost nothing
runs on bare metal any more. The code you profile executes inside a container on
a guest OS on a hypervisor on firmware, and every layer between your [process](/glossary/) and
the silicon can add latency, reorder your memory, or quietly split one "16-core
machine" into two islands with a slow strait between them. None of that is
visible in source code, and most of it is invisible in naive benchmarks. This
chapter gives the model for what each layer costs and when the cost matters
enough to architect around.

**The One-Line Reveal.** A container is a process with good manners and a VM is
hardware impersonation -- so the tax you pay is not the layer itself but the
distance between your hot data and the physical core, and NUMA is how that
distance is priced in nanoseconds per hop.

**History.** Robert Popek and David Goldberg formalized virtualization in 1974:
an architecture is virtualizable when its sensitive instructions trap to a
control program that can fake any answer. IBM mainframes lived happily inside
that theorem for decades. Commodity x86 was famously *not* virtualizable by the
letter of the theorem -- a handful of instructions silently degraded privileges
instead of trapping -- which forced VMware's binary translation (1998-2005) and
then Xen's paravirtualization (2003): change the guest so the expensive lie is
never told. Hardware extensions (Intel VT-x and AMD-V, 2006) made traps cheap,
KVM landed in the mainline kernel in 2007, and the container lineage ran in
parallel from FreeBSD jails and Solaris Zones through LXC to Docker (2013).
NUMA itself is older than all of them: Sequent and SGI shipped cache-coherent
multi-node machines in the early 1990s, and AMD's EPYC and Threadripper lines
pushed the topology into every rack and most desktops.

## 1. The virtualization tax: trap and emulate

A virtual machine is a complete hardware fiction. The guest kernel believes it
owns ring 0, real page tables, and real interrupt controllers; the hypervisor
maintains the lie. Every privileged operation -- loading page-table roots,
acknowledging interrupts, touching the local APIC timer -- is a point where the
fiction must be maintained by software.

Before hardware assist, that maintenance was brutally expensive: VMware's
binary translation rewrote guest code on the fly, and paravirtualized guests
were patched to call the hypervisor directly instead of executing instructions
that would trap. With VT-x and AMD-V, the hardware saves the guest's register
[state](/glossary/), switches to the host, and returns on a `VMEXIT` -- roughly one to two
thousand cycles per exit. The tax is therefore not a flat percentage but a
[function](/glossary/) of **exit rate**: a CPU-bound numeric [loop](/glossary/) makes almost no privileged
calls and pays nearly nothing, while a syscall-heavy or interrupt-heavy
workload pays per event.

Three cost centres dominate in practice:

<div class="table-wrap">

| Cost centre | Why it exists | Typical mitigation |
| --- | --- | --- |
| VM exits | privileged ops trap to the host | paravirt drivers, mergeable syscalls |
| Interrupt virtualization | every IRQ is routed through the VMM | posted interrupts, PV EOI |
| TLB flushes on vCPU migration | the guest TLB is tagged with an address space the host also virtualizes | guest huge pages, pinning |

</div>

The headline figure to carry: a well-tuned KVM guest on hardware assist costs
roughly **1-3% CPU** on compute-bound work, and the same guest can cost 10% or
more on network or storage paths that generate an exit per packet or per block
-- unless those paths are paravirtualized too.

## 2. The paravirt escape hatches

Paravirtualization is the admission that the guest can help: instead of
emulating a physical device faithfully, give the guest a driver that talks to
the hypervisor in the hypervisor's own terms. The canonical case is `virtio`:
the guest places descriptors into a shared ring buffer in memory and signals
the host with one hypercall, replacing the emulation dance of "write to a fake
device register, trap, decode, copy". The same philosophy extends upward:

- **virtio-blk / virtio-net** collapse I/O exits into batched ring traffic.
- **Paravirtualized clocks and spinlocks** stop the guest from calibrating
  against a clock the host has to fake, and let it yield the physical CPU
  instead of spinning in a halted vCPU while another guest waits.
- **PV TLB shootdowns and PV IPIs** turn expensive cross-vCPU interrupts into
  cheap shared-memory notes.
- **Guest huge pages** (backed by EPT/NPT on the host) shrink the second-level
  address translation's depth -- chapter 7's TLB [argument](/glossary/), iterated once more
  through the hypervisor's page tables.

The pattern generalizes: every escape hatch replaces *emulation* with
*cooperation*, and each one exists because somebody measured an exit rate first.
That ordering -- measure, then cooperate -- is the whole discipline.

## 3. Containers: a process with good manners

A container does not virtualize the machine at all. It is an ordinary process
whose view of the world is narrowed by **namespaces** (its own PID [tree](/glossary/),
network [stack](/glossary/), mount table, hostname) and whose resource consumption is capped
by **cgroups**. There is no second kernel, no instruction translation, and no
trap at privilege boundaries: a `read()` syscall from inside a container
executes the same host code path, at the same speed, as the same call from any
other process.

That is why container overhead is conventionally quoted as **approximately
zero**: the kernel path is unchanged, and the measurable costs are bookkeeping
-- a few percent on syscall-dense microbenchmarks, overlay filesystem copies on
write, a small fixed cost per network [namespace](/glossary/) crossing, and the CPU and
memory charged by cgroup accounting itself. Containers are the fleet's default
for exactly this reason: the isolation you buy (dependency hygiene, resource
ceilings, a clean crash blast radius) arrives without the instruction-level
fiction.

The honest container costs are operational rather than architectural. A
container needs a real PID 1 that reaps orphans and forwards signals -- the
classic bug [class](/glossary/) is a Zombiehorde of unreaped grandchildren slowly exhausting
the PID space. That is an init-system problem, not a performance tax, but it is
the one place a "zero overhead" layer can still leak.

## 4. NUMA topology: the price of distance

Multiprocessors were uniform once: every core reached every memory bank in the
same time. That ended when memory controllers moved onto the CPU die. A modern
socket is a **NUMA node** -- its own cores, its own memory controller, its own
DRAM -- and the nodes are joined by inter-socket links (Intel UPI, AMD
Infinity Fabric). A core reads its own node's memory fast (chapter 1's
$60\text{-}100$ ns DRAM figure) and another node's memory through the link at a
$1.3\text{-}2\times$ penalty, with the penalty growing with hop count.

Two consequences matter even below the socket boundary. A dual-CCD Ryzen
desktop is a two-node machine in miniature: a [thread](/glossary/) migrating between CCDs
changes its memory's proximity by half the L3. And an EPYC configured with
NUMA-per-socket (NPS1) presents eight "nodes" that are really one -- the BIOS
answer to a workload that was measured to hate remote access less than it
hates node-crossing bandwidth.

The inspection tools are one [command](/glossary/) each: `numactl --hardware` prints the
node map, distances, and per-node memory; `numastat` reports whether a running
process's pages actually sit on the node its threads run on. The second half of
that sentence is where the bugs live.

## 5. The first-touch rule

Linux allocates a page **on the NUMA node of the thread that first writes it**.
The rule is cheap and local, and it is also a trap: placement is decided by
whoever touched memory first, not by whoever will use it most.

The classic pathology: a master thread allocates an [array](/glossary/) and fills it with
zeros; seven worker threads then consume it in parallel. Every page sits on the
master's node, and six workers stream every byte across the inter-socket link
for the program's entire lifetime. Nothing in the code looks wrong -- the
allocation is "shared", the threads are balanced -- yet `numastat` shows one
node at 100% memory and the benchmark shows a mysteriously flat scaling curve.

The fixes, in increasing order of invasiveness:

1. **Touch it where you use it**: have each worker initialize the region it
   will own, so first-touch places pages by consumer.
2. **Pin the whole policy**: `numactl --cpunodebind=1 --membind=1 ./workload`
   keeps threads and pages on one node when the working set fits there.
3. **Interleave** (`--interleave=all`): spread pages across nodes round-robin
   when the workload is bandwidth-bound rather than latency-bound, trading the
   remote-access penalty for doubled aggregate bandwidth and freed-up local
   capacity.

Choosing among the three is a measurement decision, not a stylistic one: the
same program can want pinning when its working set fits a node and interleaving
when it does not.

## 6. The fleet case study: what runs where

The estate's infrastructure repo (SimpleInfrastructureStack) documents the
whole boundary in one diagram: one TrueNAS SCALE appliance at the centre of the
network, running roughly **42 containers** across [proxy](/glossary/), identity, CI, and
monitoring layers; a CachyOS host running four Forgejo CI runners; and a
96 TB ZFS pool underneath both. The boundary choices are worth reading
architecturally:

- **There are no service VMs.** Everything above the appliance OS is a
  container. The virtualization tax in section 1 is paid nowhere in the
  service estate -- and the corollary is that isolation between services is
  namespace-level, not address-space-level, which is why the compose files
  carry `cap_drop ALL` and `no-new-privileges` as compensating controls.
- **The appliance OS is itself the storage hypervisor.** ZFS datasets,
  snapshots, and per-stack datasets provide the isolation VM disks would have
  provided; compute and storage share one machine, so the estate's real
  contention surface is disk and network I/O, not instruction emulation.
- **The containers needed real init [semantics](/glossary/) anyway.** The estate's shim
  (EIR) gives every container a PID 1 that runs a health server, reaps
  orphaned grandchildren via `pidfd_open`, and restarts fast-failing children
  once -- the operational leak of section 3, solved at its source.
- **No NUMA pinning is configured anywhere.** That absence is the honest
  conclusion of the measure-first rule: 42 modest containers sharing one
  appliance contend on I/O queues, not on memory locality, and explicit
  `numactl` policy would add fragility without a measured win. The CI runner
  host, whose four runners do compile-shaped work, is the one place the
  question stays open -- and the answer is a benchmark, not a config edit.

## 7. Measure the tax before architecting around it

The failure mode this chapter exists to prevent is **paying complexity to
avoid a tax you never measured**. Teams split a monolith across two NUMA
nodes, pin every service with `taskset`, and reserve isolated cores -- and
discover the workload was network-bound and the pinning moved the bottleneck
into the NIC [queue](/glossary/). The defence is the same three-layer ladder as chapter 2,
translated to infrastructure:

1. **Establish the bare-metal reference** for the workload's shape: one clean
   machine, the production access pattern, the counters from chapter 2.
2. **Replay it in the container, then in the VM**, changing exactly one layer
   per run. A delta of one to three percent on compute-shaped work is the
   hardware-assist tax and should be accepted, not fought. A delta above that
   on I/O-shaped work names a missing paravirt driver or a misrouted
   interrupt, not a reason to re-architect.
3. **Only then examine topology**: `numastat` during the measured load, and
   only a demonstrable remote-access signature (per-node memory skew with flat
   scaling) earns a first-touch restructure or a pinning policy.

The escalation stops where the evidence stops. Virtualization and NUMA are
multipliers on existing behaviour, not root causes: a workload that misses
cache on bare metal misses it more expensively across a socket link, and no
hypervisor flag fixes chapter 1's layout mistakes.

## 8. In this estate

- **SimpleInfrastructureStack** (`~/dev/src/github.com/WyattAu/SimpleInfrastructureStack/.docs/architecture.md`)
  is the virtualization case study in one file: the network topology, the
  TrueNAS appliance with its ~42 containers by layer, the CachyOS CI runner
  host, the 96 TB ZFS pool, and the security table (`cap_drop ALL`,
  `no-new-privileges`) that compensates for namespace-level isolation. The
  estate's "what runs where" answer is containers on appliances -- the
  near-zero-tax boundary of section 3, chosen deliberately.
- **The EIR shim** (same repo, `stacks/` + the architecture doc's shim diagram)
  is the container boundary's fine print: docker-init, a PID 1 shim with a
  `:9101` health server, `pidfd_open`-based child exit notification, and a
  100 ms zombie reaper for grandchildren. It exists because a container is a
  process, and processes leak children -- the one tax on the "overhead
  approximately zero" claim.
- **The tuning site's hardware chapters** are this chapter's bare-metal
  companion: `sites/tuning/src/content/docs/01-cpu-tuning/cpu-fundamentals.md`
  carries the "CPU Affinity and NUMA" section (`taskset`, `numactl
  --cpunodebind=0 --membind=0`, `numactl --hardware`, `numastat`) with the
  scheduler ping-pong motivation, and `02-memory-tuning/memory-tuning.md`
  extends the picture downward through timings, channels, and virtual memory
  and swap tuning. Read them for what the hardware offers; read this chapter
  for what the layers above the hardware cost.

**Quick check.**
:::note[Quick check]

1. (E) Explain why a container's syscall executes the same host code path as an ordinary process's, while a VM's does not.
2. (E) What do the terms "NUMA node" and "remote access" describe on a two-socket server?
3. (M) A master thread allocates and zeroes an array; seven workers on other nodes then consume it for the program's lifetime. Describe the resulting pathology and the allocation rule that produced it.
4. (M) A VM shows roughly 2% overhead on a numeric benchmark but 12% on a packet-forwarding benchmark. Where does the tax concentrate, and which mechanism is the standard fix?
5. (M) Write the `numactl` invocation that binds a workload's threads and memory to node 1, and explain what goes wrong when only the threads are bound.
6. (H) Design the experiment ladder that substantiates or refutes a "near-zero overhead" claim for a hypervisor, naming the [variable](/glossary/) each run must hold [constant](/glossary/).
7. (H) Explain why enabling guest huge pages tends to help a paravirtualized VM more than it helps the identical workload on bare metal.
8. (H) Argue for or against adding explicit NUMA pinning to a 42-container appliance estate whose measured contention sits on disk and network queues, citing the decision procedure rather than taste.

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 6)</summary>
<div class="wn-spoiler-body">

Slot 3: pages go where they were first written, not where they will be read -- ask who touches the array first, and who crosses a link forever after.

Slot 6: a fair test changes one layer at a time and keeps the workload's shape fixed -- the run that abandons shape measures a different program, not a different host.

</div>
<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** A container is an ordinary host process whose namespaces narrow its view and whose cgroups cap its usage; `read()` inside it runs the identical kernel code with no privilege crossing. A VM runs a second kernel that believes it owns ring 0, so its privileged operations are intercepted and simulated by the hypervisor.
**2.** A node is one socket's cores plus its own memory controller and DRAM, joined to sibling nodes by an inter-socket link. Remote access is a thread reading memory homed on another node, paying the link's added latency and reduced bandwidth for every crossing.
**3.** Every page lands on the allocator's node because Linux homes a page at first write, so all seven workers stream their data across the inter-socket link indefinitely. Scaling goes flat while one node saturates its memory bandwidth, and nothing in the source reveals it.
**4.** It concentrates at the exit rate: forwarding generates an interrupt and a privileged device interaction per packet, each becoming a VM exit, while the numeric benchmark almost never leaves the guest. Virtio-style paravirtual drivers replace the per-packet emulation with batched shared-memory rings.
**5.** `numactl --cpunodebind=1 --membind=1 ./workload`. Threads bound without memory policy can still run on node 1 while their pages were homed elsewhere by earlier first-touch, so the process pays the crossing on every access -- pinning the CPU alone relocates the workers, not the data.
**6.** Bare metal first: same machine class, same binary, same data shape and access pattern as production. Then container-only, then VM-only, each differing from the previous run in exactly one layer; deltas on compute-shaped work near one to three percent are the expected assist tax, larger deltas on I/O-shaped work indict drivers or interrupt routing rather than the concept.
**7.** The guest's translations must already traverse two page-table systems, its own plus the extended or nested tables the hypervisor maintains; two-megabyte pages shorten both walks and stretch TLB reach, so a random-access guest recovers proportionally more. On bare metal only one walk shrinks, so the same change buys less.
**8.** Against, on this evidence: the escalation ladder spends pinning complexity only where a remote-access signature appears, and the stated bottleneck is queueing on I/O, which pinning memory locality does not shorten. The correct next step is measuring per-node skew under load; a flat skew profile means the config edit would add fragility while the queues stay saturated.

The trap is treating the layers as independent costs: a team that pins
containers onto nodes while the real contention sits in a shared disk queue
has spent its complexity budget on the tax it did not have, and the measured
win stays zero.

</div>
</details>
:::

## Cross-References

- [The Memory Hierarchy](/performance_engineering/the-memory-hierarchy/) -- the local-access cost
  model that NUMA multiplies by topology distance.
- [Measuring Before Tuning](/performance_engineering/measuring-before-tuning/) -- the ladder this
  chapter escalates before any pinning policy is written.
- [Batching](/performance_engineering/batching/) -- the same amortisation logic that makes virtio
  rings cheaper than one exit per event.
