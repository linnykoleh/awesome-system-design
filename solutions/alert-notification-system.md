<!--
title: Design an Alert Notification System
short: Alert Notification System
category: infrastructure
board: alert_notification_system
patterns: message queue; deduplication / exactly-once; escalation policy / on-call scheduling
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › Alert Notification System

<!-- END GENERATED: breadcrumb -->

# Design an Alert Notification System

Delivers every alert from a customer's agent to the right on-call engineer within 10-15 s by enqueueing alerts on a partitioned queue, deduplicating them in Redis, and driving ACK-or-escalate logic with a delay queue and durable timers.

**Patterns:** load balancer · API gateway · rate limiting · authentication & authorization (JWT/OAuth) · message queue · sharding / partitioning · deduplication / exactly-once · dead-letter queue · scheduler / delayed jobs · change data capture (CDC) · escalation policy / on-call scheduling

[![Alert Notification System architecture diagram](../excalidraw/images/alert_notification_system.png)](../excalidraw/images/alert_notification_system.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Falert_notification_system.excalidraw) · [Download .excalidraw](../excalidraw/alert_notification_system.excalidraw)

## Functional requirements

- Deliver alert to on-call engineer (core flow)
- Configure org -> teams -> engineers (CRUD)
- Configure on-call schedule (daily / weekly / monthly rotation)
- Configure escalation policy (delay, escalation chain)
- Alert history (triggered / acknowledged / resolved timestamps)
- Top-10 alerts per team / per company

## Out of scope

- Customer infrastructure: Service A/B/C, Metrics Service and Alerting Service that produce the alerts

## Non-functional requirements

- Availability - eventual consistency
- Latency &lt; 10-15 s
- Scale - 1M+ services globally; 10-100M alerts/day
- Durability - no alert loss - at-least-once delivery

## Estimates

- 1M+ services globally
- 10-100M alerts/day

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `POST` | `/api/v1/alerts` | The customer's agent sends an alert into the system |  |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **DB Cluster** |  | SQL, sharded by org\_id (alerts saved by Injection Consumer; on-call schedules read by Alert Service) |
| **Analytics DB** |  | ClickHouse (top-10, history), fed from the SQL cluster by CDC |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **Agent** | Runs in customer infrastructure and sends alerts with HTTP POST /api/v1/alerts |  |
| **DNS / VIP** | Entry point with round robin | DNS / VIP |
| **API Gateway** | Auth, rate limiting, load balancing |  |
| **Injection Service** | Validates incoming alerts and enqueues them |  |
| **Queue** | Topic 'alerts', partition key org\_id + service\_id |  |
| **Injection Consumer** | Idempotent consumer that saves alerts to the DB |  |
| **Alert Consumer** | Resolves the on-call engineer and triggers delivery |  |
| **Redis** | Deduplication for the Alert Consumer | Redis |
| **Alert Service** | On-call schedule lookup, escalation policy engine, delay queue, durable timers |  |
| **Delay queue** | Queue written by Alert Service and Delivery Service |  |
| **DLQ** | Dead-letter queue written by Alert Service; Admin UI / API also points to it |  |
| **Delivery Service** | Delivers notifications by SMS, email, call, Slack |  |
| **Admin UI / API** | Configures teams, schedules and escalation policies; admin panel |  |
| **DB Cluster** | System of record, sharded by org\_id | SQL |
| **Analytics DB** | Top-10 alerts and alert history | ClickHouse |
| **On-call Engineer** | Receives the alert and acknowledges it |  |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **Service A** → **Metrics Service**
- **Service B** → **Metrics Service**
- **Service C** → **Alerting Service**
- **Metrics Service** → **Alerting Service**
- **Alerting Service** → **Agent**
- **Agent** → **DNS / VIP**
- **DNS / VIP** → **API Gateway**
- **API Gateway** → **Injection Service**
- **Injection Service** → **Queue**
- **Queue** → **Injection Consumer**
- **Injection Consumer** → **DB Cluster**: save
- **Queue** → **Alert Consumer**
- **Alert Consumer** ↔ **Redis**
- **Alert Consumer** → **Alert Service**
- **Alert Service** ↔ **DB Cluster**: read schedule
- **Alert Service** → **Delay queue**
- **Alert Service** → **DLQ**
- **Admin UI / API** ↔ **Alert Service**: configure
- **Admin UI / API** → **DLQ**
- **Delivery Service** → **Delay queue**
- **Delivery Service** ↔ **On-call Engineer**
- **On-call Engineer** ↔ **Alert Service**: ACK; no ACK in N sec then escalate
- **DB Cluster** ↔ **Analytics DB**: CDC
- **Analytics DB** ↔ **Alert Service**: top 10

## Deep dives & trade-offs

### Ingestion path

**Decision:** Agent -> DNS / VIP (round robin) -> API Gateway (auth, rate limiting, lb) -> Injection Service that only validates and enqueues

### Queue partitioning

**Decision:** Topic 'alerts' partitioned by org\_id + service\_id

### Persistence and idempotency

**Decision:** A separate Injection Consumer reads the same topic, is idempotent and saves alerts to the SQL cluster

### Deduplication before paging

**Decision:** Alert Consumer checks Redis (dedup) before resolving on-call and triggering delivery

### Escalation

**Decision:** Alert Service looks up the on-call schedule and runs the escalation policy with a delay queue and durable timers; no ACK in N sec then escalate

### Failure handling

**Decision:** Alert Service writes failed work to a DLQ that the Admin UI / API can reach

### Sharding

**Decision:** SQL DB cluster sharded by org\_id

### Analytics

**Decision:** CDC from the SQL cluster into ClickHouse, which serves top-10 alerts and history

## Related fundamentals

- [Interview framework](../playbook/framework.md) · Interview playbook
- [Queues and Kafka](../fundamentals/queues-and-kafka.md) · Fundamentals
- [Proxies and load balancing](../fundamentals/proxies-and-load-balancing.md) · Fundamentals
- [SQL databases](../fundamentals/databases/sql.md) · Fundamentals
- [Scaling writes](../patterns/scaling-writes.md) · Patterns
- [Long-running tasks](../patterns/long-running-tasks.md) · Patterns

## Related notes

- [Notification system #1](../case-studies/notification-system-1.md) · Case study
- [Notification system #2](../case-studies/notification-system-2.md) · Case study
- [Monitoring system](../case-studies/monitoring-system.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

[Solutions](README.md) · [Distributed Cache](distributed-cache.md) →

<!-- END GENERATED: nav -->
