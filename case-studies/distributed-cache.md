<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Case studies](README.md) › Design a distributed cache system

<!-- END GENERATED: breadcrumb -->

# Design a distributed cache system

> [!NOTE]
> Source: Mikhail Smarshchok, "System Design Interview - Distributed Cache", System Design Interview YouTube channel (slides and notes).

## Requirements for a distributed cache system

![distributed_cache_system.png](../images/system.design.2/distributed_cache_system.png)

## How to organise distributed cache system

![distributed_cache_system_1.png](../images/system.design.2/distributed_cache_system_1.png)

## Choosing a cache host for a distributed cache system

- Significantly smaller fraction of keys is rehashed when a new host is added or removed.

![distributed_cache_system_2.png](../images/system.design.2/distributed_cache_system_2.png)

![distributed_cache_system_3.png](../images/system.design.2/distributed_cache_system_3.png)

## Maintaining a list of caches for a distributed cache system

- It's ok to have not up-to-date data on the replicas, due to partition, because we are building `fast` cache, so it's
  being only a cache miss.

![distributed_cache_system_4.png](../images/system.design.2/distributed_cache_system_4.png)

![distributed_cache_system_5.png](../images/system.design.2/distributed_cache_system_5.png)

## What else to consider for a distributed cache system

![distributed_cache_system_6.png](../images/system.design.2/distributed_cache_system_6.png)

## High level architecture for a distributed cache system

![distributed_cache_system_7.png](../images/system.design.2/distributed_cache_system_7.png)

<!-- BEGIN GENERATED: nav -->

---

← [Distributed Message Queue](distributed-message-queue.md) · [Case studies](README.md) · [Top K Problem #2](top-k.md) →

<!-- END GENERATED: nav -->
