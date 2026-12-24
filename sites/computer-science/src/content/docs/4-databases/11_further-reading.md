---

date: 2026-07-23T21:57:32+01:00
title: "Further Reading"
tags:
  - Computing
  - University
description: "- Silberschatz, Korth, Sudarshan: _Database System Concepts_ (7th ed.). - Ramakrishnan, Gehrke: _Database Management Systems_ (3rd ed.). - Elmasri, Navathe:"
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "computer-science", "url": "https://computer-science.wyattau.com"}, {"name": "4 Databases", "url": "https://computer-science.wyattau.com/4-databases"}, {"name": "11_further Reading", "url": "https://computer-science.wyattau.com/4-databases/further-reading"}]
}
</script>

- Silberschatz, Korth, Sudarshan: _Database System Concepts_ (7th ed.).
- Ramakrishnan, Gehrke: _Database Management Systems_ (3rd ed.).
- Elmasri, Navathe: _Fundamentals of Database Systems_ (7th ed.).
- Kleppmann: _Designing Data-Intensive Applications_ (2017).

## Intuition

Database systems are built on a tension between correctness and speed. Transactions are the promise that your money will not vanish mid-transfer, [ACID properties](/glossary/) guarantee that. Indexes are like the [index](/glossary/) at the back of a textbook, they let you find a topic without reading every page, but they take up space and slow down updates. Normalisation is the art of organising data so that each fact is stored in exactly one place, preventing the chaos of contradictory copies. [Query](/glossary/) optimisation is the database's way of finding the fastest route through a maze of joins and filters, like a GPS that recalculates when traffic changes.

## Common Pitfalls

- **Confusing 2NF and 3NF.** 2NF removes partial dependencies; 3NF removes transitive dependencies.
  **Fix:** A relation in 3NF is also in 2NF; check for non-prime attributes depending on other
  non-prime attributes.
- **Wrong [isolation](/glossary/) level.** Read uncommitted: dirty reads possible. Serializable: no anomalies but
  lowest concurrency. **Fix:** Balance [consistency](/glossary/) and performance; most applications use Read
  Committed or Repeatable Read.
- **Confusing the CAP theorem trade-offs.** A distributed system can guarantee at most 2 of:
  Consistency, Availability, Partition tolerance. **Fix:** Network partitions are inevitable; choose
  between CP (consistent but unavailable) and AP (available but eventually consistent).
- **Assuming ACID always guarantees correctness.** ACID isolation levels have different anomaly
  protections. Snapshot isolation prevents dirty reads and non-repeatable reads but allows
  write skew.
- **Denormalising without understanding the read/write ratio.** Denormalisation improves read
  performance at the cost of write [complexity](/glossary/). **Fix:** Profile the workload first; normalise by
  default, denormalise only when read-heavy.

## Worked Examples

### Example 1: Normalisation

**Problem.** Relation R(A, B, C, D) with FDs: AB → C, C → D. Is R in 3NF?

**Solution.** Key: AB. C depends on AB (partial dependency on non-prime B? No, C depends on the
full key AB). C → D: D depends on C, which is non-prime. This is a transitive dependency, violating
3NF.

Decompose: R1(A, B, C), R2(C, D). Both are in 3NF.

$\blacksquare$

### Example 2: SQL join

**Problem.** Students(ID, Name, DeptID) and Departments(DeptID, DeptName). Write SQL to list all
students with their department names.

**Solution.**
`SELECT s.Name, d.DeptName FROM Students s INNER JOIN Departments d ON s.DeptID = d.DeptID;`

$\blacksquare$

### Example 3: BCNF Decomposition

**Problem.** R(A, B, C) with FDs: AB → C, C → B. Is R in BCNF?

**Solution.** Candidate keys: AB and AC. Check each FD: AB → C: AB is a superkey (OK). C → B: C is
not a superkey (since C alone does not determine A). Thus R is not in BCNF.

Decompose: R1(C, B), R2(A, C). R1 has FD C → B (C is key, OK). R2 has no non-trivial FDs (OK).

$\blacksquare$

### Example 4: Transaction Isolation Anomalies

**Problem.** Two transactions: T1 transfers $100 from A to B, T2 reads balances. At isolation level
Read Committed, can T2 see an inconsistent state?

**Solution.** Yes: T2 could read A after T1 debits it but before T1 credits B. The total appears
reduced by \$100. This is a non-repeatable read. At Repeatable Read, T2 would see consistent
snapshot but may still see phantoms (rows appearing/disappearing in range queries). $\blacksquare$

## Summary

- Normalisation: 1NF (atomic), 2NF (no partial dependencies), 3NF (no transitive dependencies),
  BCNF.
- ACID properties: [Atomicity](/glossary/), Consistency, Isolation, Durability.
- SQL: DDL (CREATE, ALTER, DROP), DML (SELECT, INSERT, UPDATE, DELETE), DCL (GRANT, REVOKE).
- CAP theorem: distributed systems trade off consistency, availability, and partition tolerance.
- Indexing: B+ trees for range queries, hash indexes for equality lookups, bitmap indexes for
  low-cardinality columns.
- Query optimisation: cost-based selection of [join](/glossary/) algorithms (nested-loop, sort-merge, hash),
  predicate pushdown, and query plan caching.

### Academic Papers and Surveys

- Bernstein _et al._: "The Asilomar Report on Database Research", landmark ACM report on
  database research directions.
- Stonebraker _et al._: "The End of an Architectural Era (It's Time for a Complete Rewrite)",
  argues for specialised database engines over one-size-fits-all.
- DeWitt & Gray: "Parallel Database Systems: The Future of High Performance Database
  Processing", survey of shared-nothing, shared-memory, and shared-disk architectures.
- Abiteboul, Hull, Vianu: _Foundations of Databases_, rigorous treatment of database theory,
  query languages, and complexity.
- Gray _et al._: "[Transaction](/glossary/) Processing: Concepts and Techniques", encyclopedic reference
  on transaction processing, recovery, and concurrency control.

### Online Resources

- **Use The Index, Luke** (use-the-index-luke.com), practical guide to SQL indexing strategies
  with visual explainers.
- **SQL Performance Explained** by Markus Winand, focused on index usage and query optimisation.
- **CMU Database Group** lectures (YouTube), Andy Pavlo's database course covering
  architecture, storage, and modern systems.
- **VLDB Summer School**, annual summer school on database research topics.
- **DB-Engines Ranking** (db-engines.com), popularity ranking of database systems with comparison
  features.

### Topic-Specific Recommendations

<div class="table-wrap">

| Topic | Best Book | Best Online Resource |
| ------- | ----------- | --------------------- |
| Relational theory | Date: _SQL and Relational Theory_ | Stanford DB course (Widom/Ullman) |
| Query optimisation | Garcia-Molina _et al._: Ch. 15-16 | CMU 15-721 lecture notes |
| Transaction processing | Weikum & Vossen | MIT 6.830 notes |
| Distributed databases | Özsu & Valduriez | DDIA (Kleppmann) Ch. 5-9 |
| NoSQL systems | Sadalage & Fowler | MongoDB University / Cassandra docs |
| Data warehousing | Kimball & Ross | The Data Warehouse Toolkit blog |
| Graph databases | Robinson _et al._: _Graph Databases_ | Neo4j GraphAcademy |

</div>

## Cross-References

<div class="table-wrap">

| Topic       | Site       | Link                                                                                                       |
| ----------- | ---------- | ---------------------------------------------------------------------------------------------------------- |
| [Databases] | A-Level    | [View](https://alevel-sciences.wyattau.com/docs/alevel/computer-science/databases/01-relational-databases) |
| [Databases] | IB         | [View](https://ib.wyattau.com/computer-science/6-resource-management/databases/)                  |
| [Databases] | DSE        | [View](https://dse.wyattau.com/ict/3-programming-and-databases/data-management/)                 |
| [Databases] | University | [View](https://computer-science.wyattau.com/)                              |

</div>

- [Discrete Mathematics](https://mathematics.wyattau.com/docs/discrete-mathematics)
- [Algorithm Implementation](https://programming.wyattau.com/docs/algorithms)

## Key Relationships Between Normal Forms

<div class="table-wrap">

| Normal form | Condition                                | Example violation       |
| ----------- | ---------------------------------------- | ----------------------- |
| 1NF         | Atomic columns only                      | Multi-valued attribute  |
| 2NF         | No partial dependencies on candidate key | Part of composite key   |
| 3NF         | No transitive dependencies               | Non-key → non-key       |
| BCNF        | Every FD has a superkey LHS              | Non-key → part of key   |

</div>

## Recommended Reading by Topic

- **SQL & Relational Theory:** Date: _SQL and Relational Theory_ (3rd ed.), deep treatment of
  relational model fundamentals.
- **Transactions & Concurrency:** Weikum, Vossen: _Transactional Information Systems_, complete
  coverage of serialisability theory and recovery.
- **Distributed Databases:** Özsu, Valduriez: _Principles of Distributed Database Systems_,
  standard reference for distributed query processing and transaction management.
- **Performance Tuning:** Tow: _SQL Tuning_, practical guide to indexing strategies, query plan
  analysis, and [schema](/glossary/) design for performance.
- **NoSQL:** Sadalage, Fowler: _NoSQL Distilled_, overview of when to use document, graph, column,
  and key-value stores over relational databases.

## See Also

- [Database Systems](./)
- [Introduction to Database Systems](/4-databases/introduction-to-database-systems/)
- [Problem Set](/4-databases/problem-set/)

## Related in this track

- [Database Systems (Advanced)](/4-databases/databases-advanced/)
- [Distributed Databases](/4-databases/distributed-databases/)
- [Indexing](/4-databases/indexing/)
- [Introduction to Database Systems](/4-databases/introduction-to-database-systems/)
