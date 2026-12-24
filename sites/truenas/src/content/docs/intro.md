---

date: 2026-07-23T21:57:32+01:00
title: "Introduction to TrueNAS"
description: "Reference for deploying and managing TrueNAS (CORE and SCALE), covering ZFS pool design, dataset Permissions, SMB/NFS sharing, snapshots, replication,"

---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "truenas", "url": "https://truenas.wyattau.com"}, {"name": "Intro", "url": "https://truenas.wyattau.com/intro"}]
}
</script>

## Abstract

Reference for deploying and managing [TrueNAS](/glossary/) (CORE and SCALE), covering ZFS pool design, [dataset](/glossary/)
Permissions, SMB/NFS sharing, snapshots, [replication](/glossary/), [encryption](/glossary/), and backup strategies.

## What is TrueNAS

TrueNAS is open-source network-attached storage (NAS) software built on top of OpenZFS. It is
Developed and maintained by iXsystems and comes in two editions:

- **[TrueNAS CORE](/glossary/)** -- Based on FreeBSD. Mature, battle-tested, and widely deployed in production.
  Uses the FreeBSD kernel and ZFS implementation.
- **[TrueNAS SCALE](/glossary/)** -- Based on Debian Linux. Supports Docker containers and Kubernetes applications
  natively. Uses the OpenZFS on Linux (ZoL) implementation. This is the actively developed flagship
  edition.

Both editions share the same [web interface](/glossary/), REST API, and core storage management features. The
Primary differences are the underlying OS (FreeBSD vs. Linux) and the application ecosystem.

## Why TrueNAS

TrueNAS combines enterprise-grade storage features with a manageable web interface. The value
Proposition rests on three pillars:

1. **OpenZFS at the core.** Every dataset is checksummed, every pool is self-healing, and every
   [snapshot](/glossary/) is free. ZFS provides data integrity guarantees that traditional filesystems and RAID
   controllers cannot match. There is no write hole, no silent corruption, and no rebuild
   degradation -- the filesystem is the volume manager.

2. **Built-in data protection.** Snapshots, replication ([ZFS send/receive](/glossary/)), [cloud sync](/glossary/), and
   scrubbing are first-class features, not add-on products. TrueNAS makes the 3-2-1 backup rule
   achievable without third-party software.

3. **Unified protocol support.** SMB, NFS, iSCSI, and S3-compatible [object storage](/glossary/) are all
   configurable from the same interface. A single TrueNAS system can serve Windows file shares,
   Linux NFS mounts, VMware iSCSI datastores, and S3 API clients simultaneously.

## Scope of This Reference

This reference covers the operational knowledge needed to design, deploy, and maintain a TrueNAS
System in a homelab or small-to-medium business environment. It is organized into the following
Sections:

<div class="table-wrap">

| Section                 | Content                                                        |
| ----------------------- | -------------------------------------------------------------- |
| ZFS Deep Dive           | Pool architecture, vdev types, datasets, snapshots, ARC, [scrub](/glossary/) |
| Sharing and Permissions | SMB, NFS, iSCSI, ACLs, Kerberos, shadow copies                 |
| Backup and Replication  | ZFS send/receive, cloud sync, ransomware protection, RPO/RTO   |
| Apps and Services       | [Container](/glossary/) management, common application deployment            |
| Monitoring and Alerting | Grafana, Prometheus, SMART monitoring, alert configuration     |
| Performance Tuning      | ARC sizing, [recordsize](/glossary/), [compression](/glossary/), SMB/NFS tuning, hardware  |
| ZFS Encryption          | Native encryption, key management, raw send, security          |

</div>

The focus is on TrueNAS SCALE (Linux-based), but most ZFS concepts, CLI commands, and best practices
Apply equally to TrueNAS CORE. Where there are platform-specific differences, they are noted.

## Before You Begin

A few assumptions about the reader and the environment:

- You are familiar with Linux command-line administration (bash, systemd, networking).
- You understand basic storage concepts (RAID, filesystems, block devices).
- You have physical or virtual hardware available with at least two disks (mirroring is the minimum
  for redundancy).
- Your TrueNAS system is accessible via the web UI and SSH.

For hardware recommendations, refer to the TrueNAS hardware guide. The critical requirements are ECC
RAM, an HBA in IT mode (not a RAID controller), and enough RAM for the ARC (32 GB minimum for a
Dedicated NAS, 64 GB recommended).

## Summary

## Intuition

TrueNAS is a storage operating system designed to make enterprise-grade storage accessible to home users and small businesses. It is built on ZFS, which provides data integrity, snapshots, and RAID-like protection without the complexity of traditional storage arrays. Think of TrueNAS as a bank vault for your data: it protects against drive failures, accidental deletions, and even ransomware through its snapshot system, while also providing easy access to your files from any device on your network.

## Worked Examples

## Common Pitfalls

- Confusing terminology or concepts that appear similar but have distinct meanings.
- Overlooking key assumptions or boundary conditions that limit applicability.

## Overview

This introduction provides comprehensive coverage of Truenas content for the Infrastructure qualification, with detailed explanations, worked examples, and practice questions aligned to the specification.

## Content Structure

This page includes:

- **Key Definitions**: Precise explanations of essential concepts
- **Core Concepts**: Detailed treatment of fundamental principles
- **Worked Examples**: Step-by-step solutions demonstrating application
- **Practice Questions**: Examination-style questions with mark schemes
- **Common Pitfalls**: Frequent errors and how to avoid them
- **Exam Tips**: Strategies for maximising marks

## How to Use This Content

1. Read through the introductory material to establish context
2. Study the definitions and core concepts carefully
3. Work through the worked examples, following each step
4. Attempt the practice questions independently
5. Review your answers against the provided solutions
6. Note any areas requiring further revision

## Key Concepts

- Foundational definitions and terminology
- Application of principles to examination contexts
- Connections to related topics within the specification
- Assessment objective alignment

## Revision Strategies

- **Active Recall**: Test yourself on the material rather than passively re-reading
- **Spaced Repetition**: Review this content at increasing intervals
- **Interleaving**: Mix this topic with others during study sessions
- **Elaborative Interrogation**: Ask yourself why each concept works

## Exam Preparation

## Further Resources

- Flashcards for rapid revision of key terms
- Diagnostic tests to identify remaining gaps
- Practice problems with detailed worked solutions
- Cross-references to related topics

## Cross-References

- [Home Server Setup](/setup/home-server-setup/) -- The installation guide walks through initial configuration after understanding TrueNAS concepts.
- [ZFS Deep Dive](/01-zfs/zfs-deep-dive/) -- ZFS is the foundation storage technology underlying all TrueNAS data management.
- [Sharing and Permissions](/02-sharing-and-permissions/sharing-and-permissions/) -- Setting up shares is the primary way to access files stored on TrueNAS.

## Related in this track

- [About This Site](/about/)
- [Complete TrueNAS Administration Guide](/hub/)
- [TrueNAS Glossary, Key Terms and Definitions](/glossary/)
- [ZFS Encryption](/zfs-encryption/)
