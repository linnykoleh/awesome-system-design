<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Fundamentals](README.md) › Distributed consistency

<!-- END GENERATED: breadcrumb -->

# Distributed consistency

> [!NOTE]
> Source: the CAP partition example is adapted from Alex Xu, System Design Interview - An Insider's Guide, Vol. 1, ch. 6; the CAP and PACELC definitions are from Wikipedia ([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)); the PACELC diagram is probably from the ScyllaDB glossary; the CAP diagram is third-party (origin not identified).

## Quorum

- `Quorum` ensures that a sufficient number of nodes agree on a value to maintain consistency and allow the system to progress even if some nodes are unavailable.
- `Quorum` refers to a mechanism used to ensure consistency and availability of data in distributed systems. It is commonly used in databases with replication, such as Cassandra, MongoDB, or systems that implement consensus protocols like Paxos or Raft.
- The basic idea behind Quorum is that for an operation (such as a write or read) to be considered successful, a majority of replicas in the system must agree. The number of replicas required for the operation to succeed is known as the quorum.
- `Quorum Read`: If you have 5 replicas, and 3 of them must return the latest data for the read to be considered successful, this is called a quorum read.
- `Quorum Write`: For a write operation to be successful, it must be acknowledged by a majority of replicas.
- Quorum ensures that any read will always retrieve the most up-to-date replica. The general formula is:
  - `W + R > N`:
    - `W` — the number of replicas to which a write operation must be applied (write quorum).
    - `R` — the number of replicas from which a read operation must be successful (read quorum).
    - `N` — the total number of replicas.
- Advantages of using Quorum:
  - `High availability`: The system can continue to operate even if some replicas are unavailable.
  - `Consistency`: Data remains consistent across the majority of replicas.
  - `Scalability`: It is easier to scale the number of replicas in distributed systems.
- `Consensus` requires all (or a majority) of nodes to agree, while `Quorum` only requires agreement from a subset, leading to lower latency in Quorum.

## Consensus

- `Consensus` is a fundamental problem in distributed systems that requires multiple nodes to agree on a single value or a sequence of values. 
- In distributed systems, consensus is critical to keep data consistent across nodes. 
- For example:
  - In a distributed database, consensus helps ensure that all replicas agree on updates or state changes, allowing users to see consistent data even if nodes go offline temporarily.
  - Consensus algorithms ensure that all nodes agree on the leader or primary data source.
- `Consensus` requires all (or a majority) of nodes to agree, while `Quorum` only requires agreement from a subset, leading to lower latency in Quorum.
- `Consenses` helps slaves to assign a new master if the old one is down. 

## Strategies for Merging Data After a Partition

1. `Last Write Wins (LWW)` – The Most Recent Update Prevails
   - Each update is assigned a `timestamp`.
   - After reconnection, nodes keep the version with the most recent `timestamp`.
   - Problem: This can lead to data loss if multiple updates occur in parallel.
   - Example: 
     - Two users modify a bank balance: one decreases it by 10, another increases it by 20. `LWW` might keep only one of these updates, causing incorrect data.
2. `CRDT (Conflict-Free Replicated Data Types) `– Automatic Merging
   - Uses associative, commutative, and idempotent `structures` to ensure all nodes reach the same final state without conflicts.
   - Data is aggregated so that no updates are lost.
   - Example:
     - For numeric fields, a `PN-Counter` keeps track of increments and decrements separately to merge balance changes.
     - For sets, a `G-Set` ensures added elements are never lost.
   - Where is it used? CRDTs power Riak, Redis CRDT, AntidoteDB, and Akka Distributed Data.
3. `Version Vector (VV)` – Tracking Changes Per Node
   - Each node maintains a `counter of changes` for every key.
   - If two nodes have different versions, they can determine if one is a descendant of the other.
   - If versions conflict, the system may store both versions (as seen in Amazon DynamoDB).
   - Example: 
     - DynamoDB keeps multiple conflicting versions of an object, allowing the client to resolve them manually.

## CAP Theorem

- `CAP theorem` states that it is impossible for a distributed data store to simultaneously provide `more than two`
  out of the following three guarantees:
    - **Consistency** - Every read receives the most recent write or an error.
    - **Availability** - Every request receives a (non-error) response, without the guarantee that it contains the
      most recent write.
    - **Partition tolerance** - The system continues to operate despite an arbitrary number of messages being
      dropped (or delayed) by the network between nodes.

![cap_theorem.webp](../images/system.design.1/cap_theorem.webp)

- In a distributed system, `partitions` cannot be avoided, and when a partition occurs, we must
  choose between `consistency` and `availability`. `n3` goes down and cannot
  communicate with `n1` and `n2`. If clients write data to `n1` or `n2`, data cannot be propagated to
  `n3`. If data is written to n3 but not propagated to `n1` and `n2` yet, `n1` and `n2` would have stale
  data.
- If we choose `consistency` over `availability` (`CP` system), we must block all write operations to
  `n1` and `n2` to avoid data inconsistency among these three servers, which makes the system
  unavailable. Bank systems usually have extremely high consistent requirements. For
  example, it is crucial for a bank system to display the most up-to-date balance info. If
  inconsistency occurs due to a network partition, the bank system returns an error before the
  inconsistency is resolved
- If we choose `availability` over `consistency` (`AP` system), the system keeps accepting
  reads, even though it might return `stale` data. For writes, `n1` and `n2` will keep accepting writes,
  and data will be synced to `n3` when the network partition is resolved.

For some systems like financial systems, consistency is very important. For others like TikTok, where it is OK if some users get access to certain videos later than the rest, we try to aim for availability over consistency. Even in these cases, we want our system to eventually have the same view of the data. And that is called eventual consistency, where systems become consistent eventually, if not immediately.

### PACELC Theorem

![PACELC-theorem-diagram-1.webp](../images/system.design.1/PACELC-theorem-diagram-1.webp)

In case of **network partitioning** `P` in a distributed computer system, one has to choose between **availability** `A` and **consistency** `C` (as per the CAP theorem), but else `E`, even when the system is running normally in the absence of partitions, one has to choose between **latency** `L` and **loss of consistency** `C`.

- `P + A` = in case of network partitioning system will prefer availability over consistency - in other words we will allow to write even if connectivity between segments is lost
- `P + C` = n case of network partitioning system will prefer consistency over availability - in other words - we will prohibit to write if there is no connectivity between segments
- `E + L` = in case when there is no network partitioning system will wait ( `add latency` ) until data will be written to all nodes
- `E + C` = in case when there is no network partitioning system will return response to write operations even though data is not synced across all nodes ( `loss of consistency` )

<!-- BEGIN GENERATED: nav -->

---

← [Consistent Hashing](consistent-hashing.md) · [Fundamentals](README.md) · [Caching](caching.md) →

<!-- END GENERATED: nav -->
