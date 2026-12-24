---

date: 2026-07-23T21:57:32+01:00
title: "Introduction to Linux"
description: "Study notes for Introduction to Linux with worked examples, practice problems, and key concepts for exam preparation."
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "linux", "url": "https://linux.wyattau.com"}, {"name": "Intro", "url": "https://linux.wyattau.com/intro"}]
}
</script>

## What is Linux

Linux is a **Unix-like operating system [kernel](/glossary/)** first released by Linus Torvalds in 1991. When
People say "Linux" in practice, they almost always mean a **Linux distribution**, the kernel
Bundled with GNU userland, init systems, package managers, and thousands of user-space utilities.
The kernel itself is just one component; the rest of the system is what makes it usable.

The Linux kernel is licensed under **GPLv2**, which guarantees the right to use, study, modify, and
Redistribute the source code. This licensing model is the primary reason Linux dominates every
Sector from embedded devices and smartphones (Android) to supercomputers and cloud infrastructure.

```mermaid
graph TD
    A[User Space] --> B[GNU C Library - glibc]
    A --> C[System Utilities - coreutils]
    A --> D[Shells - bash/zsh]
    A --> E[Application Layer]
    B --> F[System Call Interface]
    C --> F
    D --> F
    E --> F
    F --> G[Linux Kernel]
    G --> H[Process Scheduler]
    G --> I[Memory Manager]
    G --> J[VFS Layer]
    G --> K[Network Stack]
    G --> L[Device Drivers]
    H --> M[Hardware]
    I --> M
    J --> M
    K --> M
    L --> M
```

## Kernel Architecture

The Linux kernel is a **monolithic kernel** with loadable modules. Unlike microkernels (Mach, MINIX)
Which move most services into user space, Linux runs device drivers, [file system](/glossary/) implementations,
And network protocols in kernel mode. This design trades fault isolation for performance, a buggy
Driver can crash the kernel, but system call overhead is minimal because there is no user-kernel
Context switch for kernel-internal operations.

Key subsystems:

<div class="table-wrap">

| Subsystem             | Responsibility                                         |
| --------------------- | ------------------------------------------------------ |
| **[Process](/glossary/) Scheduler** | CFS (Completely Fair Scheduler), real-time scheduling  |
| **Memory Management** | Virtual memory, page tables, SLUB/SLAB allocators, OOM |
| **VFS**               | Virtual File System, abstracts file system operations |
| **Network Stack**     | TCP/IP, netfilter, routing, socket layer               |
| **Device Model**      | `sysfs``udev`Driver model, `kobject` hierarchy         |
| **IPC**               | Pipes, shared memory, [signals](/glossary/), `epoll``eventfd`        |
| **Security**          | SELinux, [AppArmor](/glossary/), capabilities, seccomp, audit        |

</div>

## Distribution Families

Linux distributions differ primarily in package management, release model, and default configuration
Choices. The kernel is largely the same across all of them (with distribution-specific patches).

```mermaid
graph LR
    A[Debian] --> B[Ubuntu]
    A --> C[Mint]
    A --> D[Proxmox]
    E[Red Hat] --> F[RHEL]
    E --> G[Fedora]
    E --> H[CentOS Stream]
    E --> I[AlmaLinux]
    E --> J[Rocky Linux]
    K[Arch] --> L[Manjaro]
    K --> M[EndeavourOS]
    N[SUSE] --> O[openSUSE Leap]
    N --> P[openSUSE Tumbleweed]
    Q[Alpine] --> R[Lightweight Containers]
    S[Gentoo] --> T[Source-based]
```

<div class="table-wrap">

| Family  | Package Format | [Package Manager](/glossary/) | Init System | Typical Use Case              |
| ------- | -------------- | --------------- | ----------- | ----------------------------- |
| Debian  | `.deb`         | APT             | [systemd](/glossary/)     | Servers, desktops, containers |
| Red Hat | `.rpm`         | DNF             | systemd     | Enterprise servers            |
| Arch    | `.pkg.tar.zst` | [pacman](/glossary/)          | systemd     | Power users, rolling release  |
| Alpine  | `.apk`         | apk             | OpenRC      | [Docker](/glossary/) containers             |
| SUSE    | `.rpm`         | zypper          | systemd     | Enterprise, SAP workloads     |

</div>

## Why This Matters for Systems Engineers

Linux is the dominant operating system in every infrastructure domain you will encounter:

- **Cloud infrastructure**: AWS, GCP, and Azure run on custom Linux kernels (Xen, KVM, Firecracker).
- **[Container](/glossary/) orchestration**: Docker, containerd, and Kubernetes are Linux-native technologies
  built on cgroups, [namespaces](/glossary/), and overlayfs.
- **Networking**: Linux routing, netfilter, and BPF power the majority of the world"s routers and
  firewalls.
- **Embedded and IoT**: Android, OpenWrt, Yocto, all Linux underneath.
- **High-performance computing**: 100% of the TOP500 supercomputers run Linux.

Understanding Linux at the systems level, how processes are scheduled, how memory is managed, how
the network stack processes packets, how file systems journal writes, is not academic. It is the
Difference between "restarting the [service](/glossary/) fixed it" and understanding _why_ it failed and
Preventing recurrence.

## Scope of This Section

This section covers the core Linux competencies expected of a systems engineer:

1. **CLI Fundamentals**. [Shell](/glossary/) basics and core utilities
   ([shell-basics](/01-cli-fundamentals/shell-basics/),
   [core-utilities](/01-cli-fundamentals/core-utilities/))
2. **File Systems**. VFS, ext4, XFS, Btrfs, mounting
   ([filesystems-and-mounting](/02-file-systems/filesystems-and-mounting/))
3. **Process Management**. Process model, signals, cgroups, resource limits
   ([processes-and-signals](/03-process-management/processes-and-signals/))
4. **Networking**. Netfilter, namespaces, routing, troubleshooting
   ([linux-networking](/04-networking/linux-networking/))
5. **Systemd**. Service management, timers, socket activation, hardening
   ([systemd](/05-systemd/systemd/))
6. **Security**. PAM, SELinux, capabilities, seccomp, audit
   ([linux-security](/06-security/linux-security/))
7. **Package Management**. APT, DNF, Nix, [dependency](/glossary/) resolution
   ([package-management](/07-package-management/package-management/))

Editing files). The focus is on depth, understanding _how_ things work, not just _what_ commands to
Run.

## Intuition

**Linux is the foundation of modern infrastructure:** From smartphones (Android) to supercomputers to cloud servers, Linux runs the majority of the world's computing infrastructure. Understanding Linux is essential for system administration, DevOps, and cloud computing.

**Why it matters:** Linux skills are among the most sought-after in IT. The command line, file system hierarchy, and process management concepts transfer across all Unix-like systems.

**The key insight:** Linux follows the Unix philosophy, small, focused tools that do one thing well, combined via pipes to build complex workflows.

## Summary

## Worked Examples

## Common Pitfalls

- Confusing terminology or concepts that appear similar but have distinct meanings.
- Overlooking key assumptions or boundary conditions that limit applicability.
## Cross-References

- **[Site Home](../../):** Main landing page for linux notes.
- **Practice:** Practice problems for revision.

## Related in this track

- [About This Site](/about/)
- [LVM and Disk Partitioning](/lvm-and-disk-partitioning/)
- [Linux Administration Study Guide](/hub/)
- [Linux Glossary, Key Terms and Definitions](/glossary/)
