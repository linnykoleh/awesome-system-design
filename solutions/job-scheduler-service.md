<!--
title: Design a Job Scheduler
short: Job Scheduler
category: infrastructure
board: job-scheduler-service
patterns: scheduler / delayed jobs; distributed lock; retries with backoff
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › Job Scheduler

<!-- END GENERATED: breadcrumb -->

# Design a Job Scheduler

Jobs are persisted in Postgres, a scheduler polls for jobs due in the next 5 minutes and pushes them to a delay-capable priority queue, and workers execute them at least once with a distributed lock, deduplication and retries with exponential backoff to reach 10K jobs per second.

**Patterns:** API gateway · load balancer · rate limiting · authentication & authorization (JWT/OAuth) · scheduler / delayed jobs · message queue · worker pool · distributed lock · retries with backoff · dead-letter queue · idempotency keys · deduplication / exactly-once

[![Job Scheduler architecture diagram](../excalidraw/images/job-scheduler-service.png)](../excalidraw/images/job-scheduler-service.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Fjob-scheduler-service.excalidraw) · [Download .excalidraw](../excalidraw/job-scheduler-service.excalidraw)

## Functional requirements

- Users should be able to create/schedule a job (immediate, future, recurring)
- Users should be able to monitor the status of the jobs

## Non-functional requirements

- CAP theorem: availability >> consistency on job creation (every read will not see the latest write)
- Low latency on job execution (2 s)
- Scalable to 10K jobs/sec
- At-least-once execution

## Estimates

- 10K jobs per second executed

## Core entities

- Task
- Job
- User

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `POST` | `/api/v1/jobs` | Create/schedule a job (immediate, future, recurring) | Auth: `JWT \| userSession (header)`<br>Body: `{ taskType (SendEmail, ...), schedule, params }`<br>Returns: jobId |
| `GET` | `/api/v1/jobs?status&time&page&size` | Monitor the status of the jobs | Auth: `JWT \| userSession (header)`<br>Returns: Job\[\] |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **Jobs table** | id (pk) · taskId · userId · params · schedule: { type: DATE \| CRON, expression: unixTimestamp \| \* \* 10 \* 5 } | DB (Postgres) |
| **Execution table** | time · jobId · userId · status: PENDING, RUNNING, FAILED, SUCCEED · attempt | DB (Postgres) |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **User** | Creates and monitors jobs |  |
| **API Gateway** | Load balancing, auth, rate limiting |  |
| **Jobs Service** | Creates jobs and saves them to the database |  |
| **Query Service** | Retrieves jobs so users can monitor them |  |
| **DB** | Stores jobs and executions | Postgres |
| **Scheduler Service** | Polls the database for jobs due soon and enqueues them |  |
| **Priority message queue** | Queue ordered by execution time | SQS preferred; Redis Sorted Set or RabbitMQ with delivery delay also acceptable |
| **Workers** | Consume jobs, execute them, deduplicate, keep idempotency, retry, update status |  |
| **Distributed lock** | Holds a per-job lock (save/check jobId) | ZooKeeper, etcd, Redis |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **User** ↔ **API Gateway**
- **API Gateway** ↔ **Jobs Service**: create jobs
- **API Gateway** ↔ **Query Service**: monitor jobs
- **Jobs Service** ↔ **DB**: saving jobs
- **Query Service** ↔ **DB**: retrieve jobs
- **Scheduler Service** → **DB**: polling
- **Scheduler Service** → **Priority message queue**
- **Workers** → **Priority message queue**: consume jobs
- **Workers** → **DB**: update status
- **Workers** ↔ **Distributed lock**: save jobId; check jobId

## Deep dives & trade-offs

### Finding due jobs

**Decision:** The Scheduler Service polls the jobs table: SELECT \* FROM jobs WHERE status = 'SCHEDULED' AND scheduled\_at BETWEEN NOW() AND NOW() + INTERVAL '5 minutes'.

### Queue ordered by execution time

**Decision:** Use a queue with delivery delay; SQS is the preferred option, Redis Sorted Set and RabbitMQ with delivery delay are acceptable, Kafka is rejected.

**Why:** Kafka does not have a delivery delay feature; SQS offers delivery delay, retries, a dead-letter queue, high availability and visibility timeout.

### Preventing double execution

**Decision:** Lock the job for 30 s in a distributed lock (ZooKeeper, etcd, Redis); workers save/check the jobId.

**Why:** If the worker that started the job fails, the lock is removed by its TTL.

### Failures

**Decision:** If a job fails, retry it with exponential backoff; workers handle deduplication and idempotency.

## Related fundamentals

- [Long-running tasks](../patterns/long-running-tasks.md) · Patterns
- [Queues and Kafka](../fundamentals/queues-and-kafka.md) · Fundamentals
- [Locking](../fundamentals/locking.md) · Fundamentals
- [SQL databases](../fundamentals/databases/sql.md) · Fundamentals

## Related notes

- [Distributed message queue](../case-studies/distributed-message-queue.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

← [IP Access Control Gateway](ip-access-control-gateway.md) · [Solutions](README.md) · [Payment System](payment-system.md) →

<!-- END GENERATED: nav -->
