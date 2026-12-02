<!--
title: Design a User Data Deletion Service
short: User Data Deletion Service
category: infrastructure
board: delete_users_data
patterns: pub/sub; idempotency keys; data retention / deletion (GDPR)
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › User Data Deletion Service

<!-- END GENERATED: breadcrumb -->

# Design a User Data Deletion Service

A stateless deletion service records a deletion task with per-service subtasks and fans the request out over a queue (delete\_user / delete\_user\_response topics) to every service that holds user data, so a user can erase all their data within 30 days and check the task status by id.

**Patterns:** API gateway · load balancer · rate limiting · authentication & authorization (JWT/OAuth) · message queue · pub/sub · idempotency keys · data retention / deletion (GDPR) · soft delete

[![User Data Deletion Service architecture diagram](../excalidraw/images/delete_users_data.png)](../excalidraw/images/delete_users_data.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Fdelete_users_data.excalidraw) · [Download .excalidraw](../excalidraw/delete_users_data.excalidraw)

## Functional requirements

- Users should be able to delete all their data within 30 days
- Users should be able to check the deletion status by id

## Non-functional requirements

- 100M users
- 1% of users are going to delete data
- Availability >> consistency

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `DELETE` | `/api/v1/clear` | Delete all of the user's data within 30 days | Auth: `JWT \| userToken (header)`<br>Returns: 200, 404 |
| `GET` | `/api/v1/status/{taskId}` | Check the status of a deletion task by id | Returns: 200, 404 |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **Task table** | id (PK) · userId · status · createdAt · startedAt · updatedAt · subtasks: SubTask\[\] | Database (NoSQL) |
| **Subtasks table** | id (PK) · serviceId? · status · retryCount · lastError · startedAt? · updatedAt? | Database (NoSQL) |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **User** | Client that requests deletion and checks its status |  |
| **API Gateway** | Load balancing, rate limiting, auth |  |
| **User deletion service** | Stateless service that accepts deletion requests, reports status, updates subtask statuses and publishes/consumes deletion events |  |
| **Database (NoSQL) \[deletion tasks\]** | Stores deletion tasks and subtasks | NoSQL |
| **Queue Cluster** | Carries deletion events on topics delete\_user and delete\_user\_response |  |
| **Service 1** | Consumes delete\_user events and deletes all data related to the userId in its own store |  |
| **Service 2** | Consumes delete\_user events and deletes all data related to the userId in its own store |  |
| **Service N** | Consumes delete\_user events and deletes all data related to the userId in the data warehouse |  |
| **Database (NoSQL) \[Service 1\]** | Service 1 data store | NoSQL |
| **Database (NoSQL) \[Service 2\]** | Service 2 data store | NoSQL |
| **Data warehouse** | Service N data store |  |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **User** ↔ **API Gateway**
- **API Gateway** ↔ **User deletion service**: remove data; check status
- **User deletion service** ↔ **Database (NoSQL) \[deletion tasks\]**: update statuses of subtasks
- **User deletion service** ↔ **Queue Cluster**: publish/consume events
- **Queue Cluster** ↔ **Service 1**: publish/consume events
- **Queue Cluster** ↔ **Service 2**: publish/consume events
- **Queue Cluster** ↔ **Service N**: publish/consume events
- **Service 1** ↔ **Database (NoSQL) \[Service 1\]**: delete all data related to userId
- **Service 2** ↔ **Database (NoSQL) \[Service 2\]**: delete all data related to userId
- **Service N** ↔ **Data warehouse**: delete all data related to userId

## Deep dives & trade-offs

### Unresponsive services

**Decision:** If one of the services does not respond in a reasonable time, the data should be deleted manually.

**Why:** Written as a note on the diagram; no further reasoning given.

### Duplicate deletion requests

**Decision:** Add idempotency keys to handle duplicate deletion requests.

**Why:** Duplicate deletion requests must not create duplicate work (stated on the diagram).

### Soft delete

**Decision:** Do not delete the data immediately; retain it for a while (soft delete).

**Why:** Retained data helps with recovery and undo (stated on the diagram).

### Fan-out and status tracking

**Decision:** Each deletion task is split into per-service subtasks; the request goes out on the delete\_user topic and services answer on delete\_user\_response.

## Related fundamentals

- [Queues and Kafka](../fundamentals/queues-and-kafka.md) · Fundamentals
- [REST API example](../fundamentals/rest-api.md) · Fundamentals
- [Multi-step processes (the Saga pattern)](../patterns/multi-step-processes.md) · Patterns
- [Long-running tasks](../patterns/long-running-tasks.md) · Patterns

## Related notes

- [Downloading user data](../case-studies/user-data-export.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

← [URL Shortener](url-shortener.md) · [Solutions](README.md) · [Web Crawler](web-crawler.md) →

<!-- END GENERATED: nav -->
