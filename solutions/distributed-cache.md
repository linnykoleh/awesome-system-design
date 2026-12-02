<!--
title: Design a Distributed Cache
short: Distributed Cache
category: infrastructure
board: distributed_cache
patterns: consistent hashing; LRU eviction (HashMap + linked list); hot key replication with key suffixes
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › Distributed Cache

<!-- END GENERATED: breadcrumb -->

# Design a Distributed Cache

A key-value cache holding up to 1TB at 100k requests per second with sub-10ms get/set, built from LRU cache nodes placed by consistent hashing, asynchronously replicated, with hot keys spread across nodes by key suffixes.

**Patterns:** consistent hashing · sharding / partitioning · read replicas · replication & failover · scheduler / delayed jobs · LRU eviction (HashMap + linked list) · TTL expiration · gossip-based peer-to-peer replication · hot key replication with key suffixes · write batching · client-side connection pooling

[![Distributed Cache architecture diagram](../excalidraw/images/distributed_cache.png)](../excalidraw/images/distributed_cache.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Fdistributed_cache.excalidraw) · [Download .excalidraw](../excalidraw/distributed_cache.excalidraw)

## Functional requirements

- Users should be able to set, get, and delete key-value pairs.
- Users should be able to configure the expiration time for key-value pairs.
- Data should be evicted according to Least Recently Used (LRU) policy.

## Non-functional requirements

- System should be highly available. Eventual consistency is acceptable.
- System should support low latency operations (&lt; 10ms for get and set requests).
- System should be scalable to support the expected 1TB of data and 100k requests per second.

## Estimates

- Scale: need to store up to 1TB of data.
- Scale: handle a peak of up to 100k requests per second.
- Nodes for throughput: a single host is able to perform 20,000 requests per second; 100,000 / 20,000 = at least 5 nodes; \~10 nodes to handle peak.
- Nodes for storage: typical instance with 24GB RAM; 1024GB / 24GB = 43 nodes just for storage; \~50 nodes with buffer.

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `POST` | `/api/v1/{key}` | Set a key-value pair. | Body: `{ "value": "..." }` |
| `GET` | `/api/v1/{key}` | Get the value for a key. | Returns: { value: "..." } |
| `DELETE` | `/api/v1/{key}` | Delete a key-value pair. |  |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **HashMap entry** | key · value · expTime | In-memory HashMap on each cache node; each key points to a node holding the value and its expiration time |
| **Hot key copies** | user:123#1 -> Node A · user:123#2 -> Node B · user:123#3 -> Node C | Copies of a hot read key placed on different nodes via consistent hashing |
| **Sharded hot write key** | views:video123:1 · ... · views:video123:10 | A hot counter key split into 10 shards across nodes |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **User (client)** | Calls get/set/delete; batches writes, keeps a connection pool, uses consistent hashing to determine the right node and a random suffix to spread hot keys across nodes | consistent hashing, connection pool |
| **Cache node** | Holds a HashMap of key -> node (value & expTime); the value nodes are linked to each other in a chain | in-memory HashMap |
| **Janitor** | Runs every minute to remove expired nodes |  |
| **Cache cluster nodes (Node 1 .. Node N)** | Primary nodes of the cache cluster |  |
| **Read replicas** | Two asynchronous read replicas per node |  |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **User** ↔ **Cache node (HashMap)**: get/set/delete
- **Janitor** ↔ **Cache node (HashMap)**: Run every minute to remove expired nodes
- **Node 1 (value1 & expTime)** ↔ **Node 2 (value2 & expTime)**
- **Node 2 (value2 & expTime)** ↔ **Node 3 (value3 & expTime)**
- **User (batch write, connection pool)** ↔ **Cache cluster**: consistent hashing to determine the right node; random suffix to spread hot keys across nodes
- **Node 1** → **Node 1 Read Replica (x2)**: async replica
- **Node 2** → **Node 2 Read Replica (x2)**: async replica
- **Node N** → **Node N Read Replica (x2)**: async replica

## Deep dives & trade-offs

### How do we ensure our cache is highly available and fault tolerant?

**Decision:** Peer-to-peer replication (best option); asynchronous replication is acceptable; synchronous replication rejected.

**Why:** Synchronous replication gives strong consistency but write operations must wait for confirmation from all replicas before completing. Asynchronous replication follows an eventual consistency model but needs complex conflict resolution and a mechanism to promote one of the replicas to become the new primary. With peer-to-peer replication a gossip protocol ensures that changes eventually reach all nodes in the cluster.

### How can we ensure an even distribution of keys across our nodes?

**Decision:** Consistent hashing instead of a modulo operation.

**Why:** Modulo works great only when you have a fixed number of nodes. With consistent hashing, if a node is added or removed, only the keys that fall within that node's range need to be remapped, rather than having to redistribute all keys across all nodes.

### What happens if you have a hot key that is being read from a lot?

**Decision:** Copies of hot keys (best option); a dedicated hot key cache and read replicas are acceptable; vertical scaling of all nodes rejected.

**Why:** Vertical scaling is expensive and inefficient because resources are upgraded for all nodes when only some are under high load. A dedicated hot key cache adds complexity in keeping it consistent with the main cache; read replicas add significant storage and network overhead. With copies, the system monitors keys to detect hot ones, creates suffixed copies (user:123#1, #2, #3) distributed via consistent hashing; reads pick a random suffix, writes must update all copies.

### What happens if you have a hot key that is being written to a lot?

**Decision:** Write batching and sharding hot keys with a suffix.

**Why:** Write batching collects multiple writes over a short time window and applies them as a single atomic update, reducing write pressure on the cache node at the cost of a small delay in write visibility. Sharding splits a hot counter key (e.g. views:video123 into 10 shards); each write randomly selects a shard, while reads must aggregate across shards and consistency across shards is harder.

### Expiration of keys

**Decision:** A Janitor process runs every minute to remove expired nodes from the HashMap.

### LRU eviction inside a node

**Decision:** Each key in the HashMap points to a node holding value & expTime, and the nodes are drawn as a chain linked in both directions.

### Capacity planning

**Decision:** About 50 nodes, sized by storage (1TB / 24GB RAM per instance) rather than throughput (\~10 nodes).

## Related fundamentals

- [Caching](../fundamentals/caching.md) · Fundamentals
- [Consistent hashing](../fundamentals/consistent-hashing.md) · Fundamentals
- [Distributed consistency](../fundamentals/distributed-consistency.md) · Fundamentals
- [Scaling reads](../patterns/scaling-reads.md) · Patterns
- [Scaling writes](../patterns/scaling-writes.md) · Patterns

## Related notes

- [Distributed cache](../case-studies/distributed-cache.md) · Case study
- [Key-value store](../case-studies/key-value-store.md) · Case study
- [Consistent hashing](../case-studies/consistent-hashing.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

← [Alert Notification System](alert-notification-system.md) · [Solutions](README.md) · [IP Access Control Gateway](ip-access-control-gateway.md) →

<!-- END GENERATED: nav -->
