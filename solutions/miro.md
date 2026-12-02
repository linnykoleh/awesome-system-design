<!--
title: Design Miro
short: Miro
category: collaboration
board: miro
patterns: WebSockets; pub/sub; OT / CRDT
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › Miro

<!-- END GENERATED: breadcrumb -->

# Design Miro

A real-time whiteboard collaboration platform where stateful WebSocket servers share board operations through per-board Redis Pub/Sub channels, persist them asynchronously via an event stream and workers, and offload media to blob storage through pre-signed multipart uploads.

**Patterns:** API gateway · load balancer · rate limiting · authentication & authorization (JWT/OAuth) · CDN · WebSockets · pub/sub · event streaming (Kafka) · worker pool · object storage · pre-signed URLs · chunked / multipart upload · OT / CRDT · sticky sessions

[![Miro architecture diagram](../excalidraw/images/miro.png)](../excalidraw/images/miro.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Fmiro.excalidraw) · [Download .excalidraw](../excalidraw/miro.excalidraw)

## Functional requirements

- Users create a whiteboard
- Users can add and edit content (shapes, text, images)
- Users can save and share links to boards
- Users can comment on objects

## Non-functional requirements

- Low latency on real-time collaboration (&lt; 100ms)
- Different traffic bandwidth (low, high)
- Multi-platform support
- Durable/persisted data (auto save)

## Estimates

- 50M users
- 5M DAU
- 1H average session duration
- 1M boards created daily
- 50 objects per board
- 10 comments per board
- 5 media per board

## Core entities

- Board
- User
- Object
- Comment
- Media

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `POST` | `/api/v1/create` | Create a whiteboard and add content | Auth: `JWT \| userToken`<br>Body: `{ body }`<br>Returns: Board |
| `PUT` | `/api/v1/content/` | Edit content (shapes, text, images) | Auth: `JWT \| userToken`<br>Body: `{ object }`<br>Returns: 201 |
| `GET` | `/api/v1/export/{type: file \| shared_link}` | Save and share links to boards | Auth: `JWT \| userToken`<br>Returns: Board |
| `PUT` | `/api/v1/comment/{objectId}` | Comment on objects | Auth: `JWT \| userToken`<br>Body: `{ comment }`<br>Returns: 201 |
| `WS` | `` | Real-time collaboration via WebSocket; example operation message from the diagram | Body: `{ boardId: "123", operation: "MOVE", objectId: "rect-7", x: 100, y: 200 }` |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **Users table** | id (PK) · email · name | Database (SQL) |
| **Boards table** | id (PK) · ownerId · name · isPublic · createdAt · updatedAt | Database (SQL) |
| **Comments table** | id (PK) · boardId · objectId · userId · createdAt · text | Database (NoSQL) |
| **Media storage table** | id (PK) · boardId · url · type · uploadedAt · uploadedBy | Database (NoSQL) |
| **Objects table** | id (PK) · boardId · type · createdAt · createdBy | Database (NoSQL) |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **User (web, phone)** | Client over HTTP and WebSocket |  |
| **CDN** | Cache for statics and media |  |
| **API Gateway** | Load balancing, rate limiting, auth, sticky session |  |
| **Restful API Server** | Stateless; create board, upload media, share link; generates pre-signed upload URLs |  |
| **Blob storage** | Stores media; receives multipart uploads and serves downloads |  |
| **Database (SQL)** | Users and boards | SQL |
| **Database (NoSQL)** | Comments, media metadata, objects | NoSQL |
| **WebSocket Servers** | Stateful; real-time updates via WebSocket |  |
| **Cache (Redis)** | Receives saved changes from the WebSocket servers | Redis |
| **Redis Pub/Sub** | Per-board channels (board123, board345, ...); keeps track of active collaboration sessions and participants (labelled Collaboration Session Manager) | Redis |
| **Queue (Events streaming)** | Carries comments and object edits for asynchronous persistence |  |
| **Workers** | Consume the event stream and write to the NoSQL database |  |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **User (web, phone)** ↔ **API Gateway**: http, ws
- **User (web, phone)** ↔ **CDN**
- **CDN** ↔ **API Gateway**
- **User (web, phone)** ↔ **Blob storage**: multipart media uploading, download media
- **API Gateway** ↔ **Restful API Server**: create board, upload media, share link
- **API Gateway** ↔ **WebSocket Servers**: real-time updates via WS
- **Restful API Server** ↔ **Blob storage**: generate pre-signed url for upload media
- **Blob storage** → **Restful API Server**: upload media events
- **Restful API Server** ↔ **Database (SQL)**: create new board, user updates
- **Restful API Server** ↔ **Database (NoSQL)**: update media status
- **WebSocket Servers** ↔ **Cache (Redis)**: save changes
- **WebSocket Servers** → **Redis Pub/Sub**: subscribe (server1, server2, serverN)
- **Redis Pub/Sub** → **WebSocket Servers**: publish
- **WebSocket Servers** → **Queue (Events streaming)**: comments, edit objects
- **Queue (Events streaming)** → **Workers**
- **Workers** → **Database (NoSQL)**

## Deep dives & trade-offs

### User joins a board

**Decision:** The load balancer routes the WebSocket connection to a WebSocket server, which registers it in localConnections\[board\]; the first local user of a board makes that server subscribe to the Redis channel "board:&lt;id>".

**Why:** Written step-by-step flow on the diagram; each server only subscribes to channels of boards it has users for.

### Broadcasting an operation across servers

**Decision:** The client sends the operation over WebSocket; the server publishes it to the board's Redis channel; Redis Pub/Sub broadcasts it to all subscribed servers, and each forwards it to its local WebSocket clients on that board.

**Why:** Written flow: all users viewing the board see the change in real time even when connected to different servers.

### Persistence off the real-time path

**Decision:** Operations (comments, object edits) are persisted asynchronously to the database through a queue/event stream and workers.

### Media upload

**Decision:** The API server generates a pre-signed URL; the client uploads media to blob storage with multipart upload; upload events return to the API server, which updates media status in the NoSQL DB.

### Conflict resolution

**Decision:** OT and CRDT are both described; the diagram does not state which one is used.

**Why:** Written definitions: OT adjusts operations to account for concurrent changes so all users see a consistent state; CRDTs allow independent concurrent updates to replicas without real-time synchronization.

### Stateful WebSocket servers behind the gateway

**Decision:** The API Gateway uses sticky sessions in front of stateful WebSocket servers.

## Related fundamentals

- [Real-time updates](../patterns/real-time-updates.md) · Patterns
- [Operational transformation](../fundamentals/operational-transformation.md) · Fundamentals
- [CDN](../fundamentals/cdn.md) · Fundamentals
- [Queues and Kafka](../fundamentals/queues-and-kafka.md) · Fundamentals
- [Caching](../fundamentals/caching.md) · Fundamentals
- [SQL vs NoSQL](../fundamentals/databases/sql-vs-nosql.md) · Fundamentals
- [Proxies and load balancing](../fundamentals/proxies-and-load-balancing.md) · Fundamentals

## Related notes

- [Google Docs](../case-studies/google-docs.md) · Case study
- [Chat system](../case-studies/chat-system.md) · Case study
- [Dropbox](../case-studies/dropbox.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

← [LeetCode](leetcode.md) · [Solutions](README.md) · [Local Delivery Service](local-delivery-service.md) →

<!-- END GENERATED: nav -->
