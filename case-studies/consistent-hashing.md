<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Case studies](README.md) › Design Consistent hashing

<!-- END GENERATED: breadcrumb -->

# Design Consistent hashing

> [!NOTE]
> Source: Alex Xu, System Design Interview - An Insider's Guide, Vol. 1, ch. 5 (text and figures); the last ring figure is from the Apache Cassandra documentation (Dynamo architecture).

- `Consistent hashing` is a special kind of hashing such that when a
  hash table is re-sized and consistent hashing is used, only `k/n` keys need to be remapped on
  average, where `k` is the number of keys, and `n` is the number of slots. In contrast, in most
  traditional hash tables, a change in the number of array slots causes nearly all keys to be
  remapped
- The basic steps are:
    - Map servers and keys on to the ring using a uniformly distributed hash function.
    - To find out which server a key is mapped to, go clockwise from the key position until the
      first server on the ring is found

## Server lookup in Consistent hashing

- To determine which server a key is stored on, we go clockwise from the key position on the ring until a server is
  found.
- Going clockwise, `key0` is stored on server 0; `key1` is stored on server 1; `key2` is stored on server 2
  and `key3` is stored on server 3

![consistent_hashing_1.png](../images/system.design.1/consistent_hashing_1.png)

## Add a server in Consistent hashing

- After a new server 4 is added, only `key0` needs to be redistributed.
- `k1`, `k2`, and `k3` remain on the same servers. Let us take a close look at the logic.
- Before server 4 is added, `key0` is stored on server 0. Now, `key0` will be stored on server 4 because server 4 is
  the first
  server it encounters by going clockwise from `key0`’s position on the ring.
- The other keys are not redistributed based on consistent hashing algorithm.

![consistent_hashing_2.png](../images/system.design.1/consistent_hashing_2.png)

## Remove a server in Consistent hashing

- When a server is removed, only a small fraction of keys require redistribution with consistent hashing.
- When server 1 is removed, only `key1` must be remapped to server 2. The rest of the keys are unaffected.

![consistent_hashing_3.png](../images/system.design.1/consistent_hashing_3.png)

## Virtual nodes in Consistent hashing

- A `virtual node` refers to the real node, and each server is represented by multiple virtual nodes on the ring.
- The 3 is arbitrarily chosen; and in real-world systems, the number of virtual nodes is much larger.
- Instead of using `s0`, we have `s0_0`, `s0_1`, and `s0_2` to represent `server 0` on the ring.
- Similarly, `s1_0`, `s1_1`, and `s1_2` represent `server 1` on the ring.
- With virtual nodes, each server is responsible for multiple partitions.
- Partitions (edges) with label `s0` are managed by `server 0`. On the other hand, partitions with label `s1` are
  managed by `server 1`.
- As the number of `virtual nodes` increases, the distribution of keys becomes more balanced.

![consistent_hashing_4.png](../images/system.design.1/consistent_hashing_4.png)

- To find which server a key is stored on, we go `clockwise` from the key’s location and find the first `virtual node`
  encountered on the ring.

![consistent_hashing_5.png](../images/system.design.1/consistent_hashing_5.png)

## Redistribution when added server in Consistent hashing

- When a server is added or removed, a fraction of data needs to be redistributed
- `server 4` is added onto the ring. The affected range starts from `s4` (newly added node) and
  moves `anticlockwise`
  around the ring until a server is found (`s3`).
- Thus, keys located between `s3` and `s4` need to be redistributed to `s4`

![consistent_hashing_6.png](../images/system.design.1/consistent_hashing_6.png)

## Redistribution when removed server in Consistent hashing

- When a server (s1) is removed, the affected range starts from `s1` (removed node) and moves `anticlockwise` around
  the ring until a server is found (s0).
- Thus, keys located between s0 and s1 must be redistributed to s2.

![consistent_hashing_7.png](../images/system.design.1/consistent_hashing_7.png)

## Data replication in Consistent hashing

- To achieve high availability and reliability, data must be replicated asynchronously over `N`
  servers, where `N` is a configurable parameter.
- These `N` servers are chosen using the following logic:
    - after a key is mapped to a position on the hash ring, `walk clockwise` from that position
      and choose the first `N` servers on the ring to store data copies.
    - `key0` is replicated at `s1`, `s2`, and `s3`

![replication_in_consistent_hashing.png](../images/system.design.1/replication_in_consistent_hashing.png)

![replication_in_consistent_hashing_1.png](../images/system.design.1/replication_in_consistent_hashing_1.png)

<!-- BEGIN GENERATED: nav -->

---

← [Design Rate Limiter #2](rate-limiter-2.md) · [Case studies](README.md) · [Design a key-value store](key-value-store.md) →

<!-- END GENERATED: nav -->
