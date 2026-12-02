<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › Patterns

<!-- END GENERATED: breadcrumb -->

# Patterns

Reusable solutions to problems that come up again and again: architecture styles for high-load systems, real-time updates, contention, multi-step processes, scaling reads and writes, long-running tasks and microservice patterns.

| Page | What's inside |
| --- | --- |
| [High-load architecture](high-load-architecture.md) | Principles of high-load applications and the main architecture patterns: load balancer, N-tier, event notification, event-carried state transfer, event sourcing, CQRS, map-reduce, microservices. |
| [Real-time Updates](real-time-updates.md) | Client-server protocols for real-time updates (polling, long polling, SSE, WebSockets, WebRTC) and server-to-server push and pull. |
| [Dealing with Contention](contention.md) | Handling contention: conditional writes, pessimistic locking, optimistic concurrency control, isolation levels and distributed locks (Redis, database columns, ZooKeeper/etcd). |
| [Multi-step processes (the Saga pattern)](multi-step-processes.md) | Coordinating multi-step processes with the Saga pattern: choreography vs orchestration. |
| [Scaling reads](scaling-reads.md) | Scaling reads: optimizing the database, scaling it horizontally, and adding caching layers and CDNs. |
| [Scaling writes](scaling-writes.md) | Scaling writes: vertical scaling and database choice, sharding, queues and load shedding for bursts, batching and hierarchical aggregation. |
| [Managing Long Running Tasks](long-running-tasks.md) | Splitting heavy requests into an immediate acknowledgment and background work in a queue with workers, real-world examples, and handling repeated failures. |
| [Microservices design patterns](microservices.md) | Microservice patterns: strangler fig, API gateway (and how it differs from a load balancer), BFF, service discovery, circuit breaker, bulkhead, retry, sidecar, saga, event-driven and CQRS. |
| [Cloud design patterns](cloud-design-patterns.md) | An overview chart of cloud design patterns. |
