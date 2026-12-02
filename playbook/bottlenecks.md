<!-- origin: own -->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Interview playbook](README.md) › Common Bottlenecks

<!-- END GENERATED: breadcrumb -->

# Common Bottlenecks

## Database bottleneck

- Symptoms:
  - slow queries
  - connection pool exhaustion
  - high write latency
  - table locks
  - replication lag
- Solutions:
  - indexes
  - caching
  - read replicas
  - partitioning/sharding
  - denormalization
  - batching
- Senior signal: "At moderate scale the database usually becomes the first bottleneck."

## Network bottleneck

- Problems:
  - Every service waits on another service.
    - API → User Service → Auth Service → Billing Service → Recommendation Service
  - bandwidth between regions
  - One slow service slows entire request chain.
- Solutions:
  - caching
  - async processing
  - parallel calls
  - circuit breakers
  - timeouts

## Disk I/O bottleneck

-  IOPS limits on cloud volumes, log writes, fsync cost.

## Hot Partitions bottleneck

- Very common in distributed systems.
- Example:
  - all traffic goes to one Kafka partition
  - celebrity user
  - single Redis key
  - timestamp-based partitioning
- Solutions:
  - better partition key
    - hash(userId)
  - consistent hashing
    - many virtual partitions per node
  - Replication of Hot Data
  - Adaptive Load Balancing
  - Randomized Sharding
    - Instead of: user:123
    - Use: user:123:1, user:123:2, user:123:3
    - Tradeoff
      - writes scale better
      - reads become more expensive
  - Celebrity profile cache on:
    - CDN
    - Redis
    - local memory cache

## Cache Miss Storm bottleneck

- Problem:
  - Popular cache entry expires.
  - Thousands of requests hit DB simultaneously.
- Solutions:
  - probabilistic expiration
  - request coalescing
  - stale-while-revalidate
  - distributed locks
  - Cache stampede

<!-- BEGIN GENERATED: nav -->

---

← [System Design Cheat Sheet](cheat-sheet.md) · [Interview playbook](README.md)

<!-- END GENERATED: nav -->
