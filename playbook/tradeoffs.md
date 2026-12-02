<!-- origin: own -->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Interview playbook](README.md) › Common tradeoffs

<!-- END GENERATED: breadcrumb -->

# Common tradeoffs

## 1. Consistency vs Availability (CAP)

- During a network partition you must choose one.
- `CP` (consistency) — reject requests rather than serve stale data. Banking, inventory, bookings.
- `AP` (availability) — serve a possibly stale response, reconcile later. Social feeds, DNS, shopping carts.
- Interview phrase: "For user profile updates I would prioritize consistency, but for feed generation eventual consistency is acceptable."

## 2. Strong vs Eventual Consistency

- `Strong` — every read sees the latest write. Simpler reasoning, higher latency, harder to scale. Use for: payments, auth, unique constraints.
- `Eventual` — replicas converge over time. Cheap, scales well, but reads may be stale. Use for: timelines, view counts, recommendations, DNS.

## 3. Latency vs Throughput

- `Low Latency` — time for a single request. Optimize with caching, CDN, fewer hops, smaller payloads.
  - Fast response
  - More resources
  - Smaller batches
- `High Throughput` — requests per second. Optimize with batching, async processing, parallelism.
  - More requests/sec
  - Better batching
  - Larger queues
- Batching and queuing trade latency for throughput. Real-time systems (chat, gaming) prioritize latency; data pipelines and analytics prioritize throughput.
- Example:
  - Trading system → latency
  - Analytics → throughput
- Common techniques:
  - batching
  - buffering
  - async processing
  - caching

## 4. SQL vs NoSQL

- `SQL` (relational) — ACID, joins, strong schema, mature tooling. Vertical scale by default; horizontal scale is painful. Use for: financial data, orders, anything relational, complex queries.
- `NoSQL` — flexible schema, built for horizontal scale, weaker consistency by default. Use for feeds, logs, analytics, massive scale, flexible schema
  - Key-value (Redis, DynamoDB) — fastest, dumbest queries
  - Document (MongoDB) — flexible, nested data
  - Wide-column (Cassandra, ScyllaDB) — write-heavy, time-series
  - Graph (Neo4j) — relationship-heavy traversals
- Interview phrase: "I would choose PostgreSQL initially because consistency and transactional guarantees are more important than horizontal write scalability at this stage."

## 5. Vertical vs Horizontal Scaling

- `Vertical (scale up) `— bigger box. Simple, no code changes, hits a ceiling, single point of failure, expensive at the top end.
  - Bigger machine
  - Simpler
  - Hardware limits
  - Easier DB upgrades
- `Horizontal (scale out)` — more boxes. Effectively unlimited, fault-tolerant, but requires stateless services or sharding, plus orchestration and data partitioning logic.
  - More machines
  - More scalable
  - Distributed complexity
  - Sharding needed
- Most real systems start vertical and move horizontal when forced to.
- Interview answer: "Vertical scaling is usually the first step because it is operationally cheaper."

## 6. Normalization vs Denormalization

- `Normalized` — no duplication, easy writes, consistent updates, but joins on every read.
- `Denormalized` — duplicate data for fast single-table reads. Updates become writes to many places; risk of drift.
- Read-heavy workloads (feeds, profiles, dashboards) lean denormalized. OLTP leans normalized.
- Denormalization is common in distributed systems.

## 7. Monolith vs Microservices

- `Monolith` — one codebase, one deploy. 
  - Simple deployment
  - Easier local development
  - Easier transactions
  - Hard to scale teams
- `Microservices`  
  - language freedom
  - Independent scaling
  - Team autonomy
  - Pays a heavy tax: distributed transactions, network failures, observability, service discovery, deployment complexity.
- Default to monolith. Split when team or load makes it hurt.

## 8. Synchronous vs Asynchronous

- `Synchronous` (REST/gRPC) — caller waits. Simple flow, immediate errors, but couples availability — slow downstream slows you.
- `Asynchronous` (queues, events) — fire and forget. Better throughput, isolates failures, analytics, background jobs, smooths load spikes. Adds complexity: eventual consistency, idempotency, retries, dead-letter queues.
- Use async for anything the user doesn't need to wait on: email, video transcoding, notifications, analytics.
- Interview phrase: "Critical user flows stay synchronous, heavy processing moves to async pipelines."

## 9. Push vs Pull

- `Push` (server → client / producer → consumer) — real-time, low latency, no wasted polls, but harder to handle slow consumers, needs persistent connections (WebSocket, SSE).
- `Pull` (client polls) — simple, client controls rate, but wasted requests and higher latency, polling.
- Hybrid: long polling, or push notifications with pull on reconnect.
- Example:
  - Chat → push
  - Metrics dashboards → pull

## 10. Batch vs Stream Processing

- `Batch` (Spark, Hadoop) — high throughput, simpler semantics, results delayed by the batch window. Use for: daily reports, ETL, model training.
- `Stream` (Flink, Kafka Streams) — low latency, continuous, harder to reason about (windowing, watermarks, late events). Use for: fraud detection, real-time dashboards, alerting.
- Example:
  - Night analytics → batch
  - Fraud detection → stream

## 11. Caching strategy

- `Read-through / cache-aside` — app fills cache on miss. Simple, but first request is slow; risk of stale data.
- `Write-through` — write to cache and DB together. Cache always freаsh; writes are slower.
- `Write-back (write-behind)` — write to cache, flush to DB async. Fast writes, risk of data loss on crash.
- `Write-around` — write straight to DB, skip cache. Good when written data is rarely read soon after.
- Invalidation strategy matters more than the algorithm — TTL, explicit invalidation, or versioning.

## 12. Replication: Single-Leader / Multi-Leader / Leaderless

- `Single-leader (primary-replica)` — easy to reason about, strong consistency on the leader, but leader is a bottleneck and SPOF until failover.
- `Multi-leader` — accepts writes in multiple regions, better write availability and locality. Conflict resolution is hard (last-write-wins loses data).
- `Leaderless` (Dynamo-style — Cassandra, Riak) — any node accepts writes, quorum reads/writes (R + W > N). Highly available, eventual consistency, conflict resolution via vector clocks or app logic.

## 13. Sharding Strategies

- `Range-based` — easy range queries, but risks hotspots (sequential IDs all hit the latest shard).
- `Hash-based` — even distribution, terrible for range queries.
- `Consistent hashing` — minimizes resharding when nodes are added/removed. Standard for distributed caches and Dynamo-style stores.
- `Directory/lookup-based` — flexible, but the lookup service becomes a SPOF.

## 14. REST vs gRPC vs GraphQL

- `REST` — ubiquitous, cacheable, human-readable, but verbose and prone to over/under-fetching.
- `gRPC` — binary, fast, strongly typed (protobuf), streaming. Worse browser support, harder debugging, tight coupling on schema versions. Great for internal service-to-service.
- `GraphQL` — client picks exactly what it needs; one endpoint. Solves over-fetching but moves complexity to the server (resolvers, N+1, caching, rate limiting).

## 15. Load Balancing: L4 vs L7

- `L4 (TCP)` — fast, simple, protocol-agnostic. Can't make routing decisions based on content.
- `L7 (HTTP)` — routes by path, header, cookie. Enables canaries, A/B, sticky sessions. Higher CPU cost, must terminate TLS.

## 16. Stateful vs Stateless Services

- `Stateless` — any instance handles any request. Trivial to scale and replace. Push state to DB, cache, or client.
- `Stateful` — instance holds session/connection state (WebSocket servers, game servers). Harder to scale, needs sticky sessions or state replication.- 
- Default to stateless. State belongs in dedicated storage.

## 17. Optimistic vs Pessimistic Locking

- `Optimistic` (version numbers, CAS) — assume conflicts are rare, detect on write, retry on conflict. Great for low-contention workloads.
- `Pessimistic` (row locks, distributed locks) — acquire lock before changes. Safer under contention, but risks deadlocks and reduces throughput.

## 18. Message Delivery Guarantees

- `At-most-once` — fast, may drop messages. Use for: metrics, logs where loss is acceptable.
- `At-least-once` — never lost, may be duplicated. Requires idempotent consumers. Default for most systems.
- `Exactly-once` — hard, expensive, often a marketing claim. Achievable end-to-end with transactional outbox + idempotency keys.

<!-- BEGIN GENERATED: nav -->

---

← [Interview framework](framework.md) · [Interview playbook](README.md) · [System Design Cheat Sheet](cheat-sheet.md) →

<!-- END GENERATED: nav -->
