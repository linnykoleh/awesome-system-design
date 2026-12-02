<!--
title: Design a Metrics Monitoring System
short: Metrics Monitoring System
category: analytics
board: metrics-monitoring
patterns: time-series storage; stream processing; rollup / downsampling
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › Metrics Monitoring System

<!-- END GENERATED: breadcrumb -->

# Design a Metrics Monitoring System

A metrics monitoring and alerting system that takes 5M metrics per second from batching agents on 500k servers through Kafka into a time-series database with rollups, serves PromQL dashboard queries through a Redis-cached query service, and fires alerts from both a cron-based alerts service and a real-time Flink path.

**Patterns:** API gateway · load balancer · rate limiting · authentication & authorization (JWT/OAuth) · event streaming (Kafka) · time-series storage · stream processing · scheduler / delayed jobs · observability (metrics, logs, alerts) · query response cache (Redis) · rollup / downsampling · client-side batching agent

[![Metrics Monitoring System architecture diagram](../excalidraw/images/metrics-monitoring.png)](../excalidraw/images/metrics-monitoring.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Fmetrics-monitoring.excalidraw) · [Download .excalidraw](../excalidraw/metrics-monitoring.excalidraw)

## Functional requirements

- Ingest metrics (CPU, memory, errors)
- Query and visualize metrics (time ranges, filters)
- Users define alert rules/thresholds
- Users receive notifications when alerts fire

## Non-functional requirements

- Availability >> consistency; eventual consistency is OK
- Support 5M metrics per second and 500k servers
- Handle late/out-of-order data gracefully
- Low latency for rendering metrics in a dashboard (\~2s)
- Alert latency &lt; 1 minute

## Estimates

- 500k servers
- 100 metrics
- 10s emission frequency
- 5M metrics per second

## Core entities

- Metric (e.g. CPU)
- Label (e.g. region, service name)
- Series (metrics + labels over time)
- Alert rule (e.g. if CPU exceeds 90% for 5 minutes)
- Dashboard (collection of series and metadata)

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `POST` | `/api/v1/metrics/inject` | Ingest metrics (CPU, memory, errors) | Auth: `JWT`<br>Body: `{ metrics: [ { name: "cpu_usage", labels: ["west", "arm", "web"], value: 0.75, timestamp: 146543334 } ] }` |
| `GET` | `/api/v1/metrics/query?q=avg(cpu_usage(region="west"))&start=x&end=y` | Query and visualize metrics (time ranges, filters) | Auth: `JWT`<br>Returns: Metrics |
| `POST` | `/api/v1/alert/rules` | Define alert rules/thresholds | Auth: `JWT`<br>Body: `{ name, query: avg(cpu_usage(region="west")), for: 5m, notifications: ["slack", "email"] }` |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **Metrics** | id · name · labels · value · timestamp | Time Series Database |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **Servers (500K)** | Monitored hosts; each runs an agent that batches metrics and sends them to the API gateway |  |
| **API Gateway** | Load balancing, rate limiting, auth |  |
| **Injection Service** | Receives metric batches and writes them to Kafka (drawn as several instances) |  |
| **Kafka** | Buffer of incoming metrics | Kafka |
| **Ingestion Consumer** | Consumes metrics from Kafka and writes them to the time-series database (drawn as several instances) |  |
| **Time Series Database** | Stores metrics; rolls data up from 10s to 1h and 1d | InfluxDB, VictoriaMetrics (named as options) |
| **Query service** | Runs PromQL queries against the time-series database and caches responses in Redis | PromQL |
| **Redis** | Caches query responses | Redis |
| **Dashboard service** | Renders dashboards through the query service |  |
| **User** | Creates alerts |  |
| **Alerts service** | Stores alert rules, checks the time-series database on a cron and triggers notifications (drawn as several instances) |  |
| **Alerts Database** | Stores alert rules |  |
| **Realtime Alerts** | Evaluates alerts directly on the Kafka stream and triggers notifications | Flink |
| **Notification service** | Sends alert notifications to Slack, Pager and Email |  |
| **Notification Database** | Stores notifications |  |
| **Slack / Pager / Email** | Notification channels |  |

### Flows

<sub>→ one way · ↔ both ways · ⇢ dashed line in the diagram</sub>

- **Agent** → **API Gateway**
- **API Gateway** ↔ **Injection Service**
- **Injection Service** → **Kafka**
- **Kafka** ⇢ **Ingestion Consumer**: arrowhead drawn at Kafka (consumer reads from Kafka)
- **Ingestion Consumer** → **Time Series Database**
- **Time Series Database** ⇢ **Time Series Database**: rollup 10s -> 1h, 1d
- **Query service** ↔ **Time Series Database**
- **Dashboard service** ↔ **Query service**
- **Query service** ↔ **Redis**
- **User** → **Alerts service**: create alert
- **Alerts service** ↔ **Alerts Database**
- **Alerts service** → **Time Series Database**
- **Alerts service** → **Notification service**
- **Kafka** ⇢ **Realtime Alerts**: arrowhead drawn at Kafka (Flink reads from Kafka)
- **Realtime Alerts** → **Notification service**
- **Notification service** → **Notification Database**
- **Notification service** → **Slack**
- **Notification service** → **Pager**
- **Notification service** → **Email**

## Deep dives & trade-offs

### Metrics database

**Decision:** A time-series database (InfluxDB, VictoriaMetrics) instead of MySQL/Postgres.

**Why:** MySQL/Postgres are marked bad for queries and for a large volume of writes.

### Downsampling

**Decision:** Roll data up from 10s resolution to 1h and 1d inside the time-series database.

### Two alerting paths

**Decision:** An alerts service checks the time-series database on a cron, and a Flink job evaluates alerts directly on the Kafka stream; both go through the notification service to Slack, Pager and Email.

### Ingestion buffering

**Decision:** Agents batch metrics on each server, and the injection service writes them to Kafka, from which ingestion consumers write to the time-series database.

### Dashboard queries

**Decision:** The query service runs PromQL and caches responses in Redis.

## Related fundamentals

- [Monitoring and load testing](../fundamentals/monitoring-and-load-testing.md) · Fundamentals
- [Queues and Kafka](../fundamentals/queues-and-kafka.md) · Fundamentals
- [Caching](../fundamentals/caching.md) · Fundamentals
- [NoSQL databases](../fundamentals/databases/nosql.md) · Fundamentals
- [Scaling writes](../patterns/scaling-writes.md) · Patterns
- [Proxies and load balancing](../fundamentals/proxies-and-load-balancing.md) · Fundamentals

## Related notes

- [Monitoring system](../case-studies/monitoring-system.md) · Case study
- [Notification system #1](../case-studies/notification-system-1.md) · Case study
- [Notification system #2](../case-studies/notification-system-2.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

← [Distributed Logging System](logging-system.md) · [Solutions](README.md) · [Post Search](post-search.md) →

<!-- END GENERATED: nav -->
