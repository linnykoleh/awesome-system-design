<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Fundamentals](README.md) › Consistent Hashing

<!-- END GENERATED: breadcrumb -->

# Consistent Hashing

> [!NOTE]
> Source: the definition is from Wikipedia, 'Consistent hashing' ([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)); the ring illustration is third-party (origin not identified).

- `Consistent hashing` is a special kind of hashing such that when a hash table is resized, only `K/n` keys need to
  be remapped on average, where `K` is the number of keys, and `n` is the number of slots. `Consistent hashing` is
  useful in situations where we need to add or remove nodes without significant reorganization of the data. It is
  also useful for caching, where we need to store cached data on multiple machines, and we want to add or remove
  machines without invalidating all the cached data.
- Servers put in `circle` placed by key hash of their `IP address`. When we need to add new server, we just add it to
  circle and place it by hash of its IP address. When we need to remove server, we just remove it from circle.
- We move `clockwise` from the hash of the key we are looking for. The first server we come to is the server that
  stores the value for that key.
- The idea of `consistent hashing` is to distribute the load evenly across the servers. When a new server is added,
  only a small portion of the keys need to be remapped. When a server is removed, the keys that were assigned to
  that server are evenly distributed among the remaining servers.

![Consistent Hashing.png](../images/system.design.1/Consistent_Hashing.png)

<!-- BEGIN GENERATED: nav -->

---

← [Proxies and load balancing](proxies-and-load-balancing.md) · [Fundamentals](README.md) · [Distributed consistency](distributed-consistency.md) →

<!-- END GENERATED: nav -->
