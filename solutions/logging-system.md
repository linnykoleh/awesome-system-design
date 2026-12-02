<!--
title: Design a Distributed Logging System
short: Distributed Logging System
category: analytics
board: logging-system
patterns: message queue; change data capture (CDC); search index (inverted index)
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › Distributed Logging System

<!-- END GENERATED: breadcrumb -->

# Design a Distributed Logging System

Accepts log writes with \~10 ms latency through a queue into Cassandra hot storage, indexes them into Elasticsearch by CDC for range and sorted queries, and rotates week-old logs to cold storage.

**Patterns:** API gateway · load balancer · rate limiting · authentication & authorization (JWT/OAuth) · message queue · change data capture (CDC) · search index (inverted index) · cache-aside cache · data retention / deletion (GDPR)

[![Distributed Logging System architecture diagram](../excalidraw/images/logging-system.png)](../excalidraw/images/logging-system.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Flogging-system.excalidraw) · [Download .excalidraw](../excalidraw/logging-system.excalidraw)

## Functional requirements

- System should be able to write logs
- System should be able to visualize logs: range queries; sorting asc/desc; sorting according to the services

## Non-functional requirements

- Availability >> consistency
- Low latency (\~10 ms) for writing logs
- Configurable log rotation policy
- Hot and cold storage

## Estimates

- 1K writes per second
- Read to write 1:10
- 100 GB of logs per day

## Core entities

- Log
- User

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `POST` | `/api/v1/logs` | Write a log | Body: `{ body }`<br>Returns: 200, 500 |
| `GET` | `/api/v1/logs?terms={}&startTime={}&endTime={}&sort={}&pageSize={}&pageNum={}` | Search logs | Returns: Log\[\] (200, 500) |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **Log table** | id · clientId · data · createdAt · ... | Cassandra (hot storage, 1 week) |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **Client** | Writes and reads logs |  |
| **API gateway** | Load balancing, rate limiting, auth |  |
| **Queue** | Buffers log writes between the API gateway and the Write logs service |  |
| **Write logs service** | Writes logs to hot storage; provides the contract for clients |  |
| **Read logs service** | Serves log reads from Elasticsearch, then cold storage |  |
| **Cache** | Saves responses for requests and returns the cached result for the same request (cache-aside) | Redis |
| **Hot storage** | Logs for 1 week | Cassandra |
| **Search store** | Logs for 1 week, fed by CDC | Elasticsearch |
| **Cold storage** | Historical logs |  |
| **Historical logs rotator** | Every 1 week moves logs from hot storage to cold storage |  |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **Client** ↔ **API gateway**
- **API gateway** ↔ **Read logs service**: read log
- **API gateway** ↔ **Queue**: write log
- **Queue** ↔ **Write logs service**
- **Write logs service** ↔ **Hot storage**: write log
- **Hot storage** ↔ **Search store**: CDC
- **Read logs service** ↔ **Cache**
- **Read logs service** ↔ **Search store**: read log #1
- **Read logs service** → **Cold storage**: read log #2
- **Historical logs rotator** → **Hot storage**
- **Historical logs rotator** → **Cold storage**

## Deep dives & trade-offs

### Write path

**Decision:** API gateway -> queue -> Write logs service -> Cassandra hot storage

### Search

**Decision:** Cassandra changes flow to Elasticsearch by CDC; Read logs service reads Elasticsearch first (read log #1)

### Hot and cold storage

**Decision:** Hot storage keeps 1 week; a historical logs rotator moves logs to cold storage every week; reads fall back to cold storage (read log #2)

### Read caching

**Decision:** Redis saves the responses for requests and returns the cached result for the same request (cache-aside strategy)

**Why:** Same request returns the cached result.

## Related fundamentals

- [Interview framework](../playbook/framework.md) · Interview playbook
- [Cassandra](../fundamentals/databases/cassandra.md) · Fundamentals
- [Elasticsearch](../fundamentals/databases/elasticsearch.md) · Fundamentals
- [NoSQL databases](../fundamentals/databases/nosql.md) · Fundamentals
- [Caching](../fundamentals/caching.md) · Fundamentals
- [Queues and Kafka](../fundamentals/queues-and-kafka.md) · Fundamentals
- [Scaling writes](../patterns/scaling-writes.md) · Patterns

## Related notes

- [Monitoring system](../case-studies/monitoring-system.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

← [Ad Click Aggregator](ad-click-aggregator.md) · [Solutions](README.md) · [Metrics Monitoring System](metrics-monitoring.md) →

<!-- END GENERATED: nav -->
