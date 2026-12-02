<!--
title: Design Live Comments
short: Live Comments
category: messaging
board: live-comments
patterns: server-sent events (SSE); pub/sub; sharding / partitioning
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › Live Comments

<!-- END GENERATED: breadcrumb -->

# Design Live Comments

Comments on live videos where stateless comment services store each comment and publish it to Redis Pub/Sub partitioned by videoId, and stateful realtime servers subscribe only to the videos their viewers watch and push comments to them over Server-Sent Events.

**Patterns:** API gateway · load balancer · rate limiting · authentication & authorization (JWT/OAuth) · server-sent events (SSE) · pub/sub · sharding / partitioning · comment cache with TTL

[![Live Comments architecture diagram](../excalidraw/images/live-comments.png)](../excalidraw/images/live-comments.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Flive-comments.excalidraw) · [Download .excalidraw](../excalidraw/live-comments.excalidraw)

> [!NOTE]
> This board includes pasted third-party illustrations or screenshots; they are not covered by this repository's license.

## Functional requirements

- Users can write comments
- Users can see other comments in near real time
- Users can see comments posted before they joined

## Non-functional requirements

- Availability >> consistency for comment creation
- Low latency (\~200ms) for comment broadcast
- Scale to millions of videos
- Scale to thousands of comments per second

## Core entities

- Comment
- User
- Live Video

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `POST` | `/api/v1/comments/{liveVideoId}` | Write a comment | Auth: `JWT \| userToken`<br>Body: `{ Comment }`<br>Returns: 200, 500 |
| `SSE` | `getComment(liveVideoId)` | See other comments in near real time | Returns: Comment\[\] |
| `GET` | `/api/v1/comments/{liveVideoId}/history?pageSize={}&pageNum={}` | See comments posted before the user joined | Auth: `JWT \| userToken`<br>Returns: Comment\[\] |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **Comment table** | id (pk) · videoId (index) · authorId · content · createdAt | Database (SQL/NoSQL) |
| **Comment cache** | key: userId:videoId · value: comment\[\] · TTL 5m | Cache |
| **Realtime server connection map** | videoId -> \[SSE connections\] · e.g. Realtime Server #1: { video1: \[sseConn1, sseConn2\], video2: \[sseConn3\] } · e.g. Realtime Server #2: { video1: \[sseConn4\], video3: \[sseConn5, sseConn6\] } | Local memory of each realtime comment server |
| **Servers per video** | key: video:{videoId}:servers · value: set of serverIds | Redis (from the code snippet) |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **User** | Viewer who writes comments and receives them over SSE |  |
| **API Gateway** | Load balancing, rate limiting, auth |  |
| **Comment services** | Stateless (100+ servers); write comments and return old comments over HTTP, save/read comments in the database, use the cache and publish(videoId, comment) for broadcasting |  |
| **Cache** | Holds comments per userId:videoId with a 5 minute TTL |  |
| **Database** | Stores comments | SQL/NoSQL |
| **Pub/Sub** | Channels per video (v1..v6) used for comment broadcasting | Redis |
| **Realtime comment services** | Stateful (1000+ servers); hold SSE connections, subscribe(videoId) to the channels they need and push comments to viewers |  |

### Flows

<sub>→ one way · ↔ both ways · ⇢ dashed line in the diagram</sub>

- **User** ↔ **API Gateway**
- **API Gateway** ↔ **Comment services**: write comment (http)
- **API Gateway** ↔ **Comment services**: get old comments (http)
- **Comment services** ↔ **Database**: save/read comments
- **Comment services** ↔ **Cache**
- **Comment services** ⇢ **Pub/Sub**: comment broadcasting, publish(videoId, comment)
- **Realtime comment services** ⇢ **Pub/Sub**: every server listens to the channels it cares about, subscribe(videoId)
- **Realtime comment services** ⇢ **User**: SSE connection to the viewer

## Deep dives & trade-offs

### Broadcasting comments in real time

**Decision:** Server-Sent Events (SSE). Polling is rejected; WebSockets are marked acceptable but not preferred.

**Why:** SSE: the server pushes data to the client in real time (unidirectional), over HTTP, with built-in browser support for reconnection, like a long-running HTTP request. Against WebSockets: the read/write ratio is not balanced, a two-way channel per viewer does not make sense, its own protocol, infrastructure needs upgrading. No reason is written for rejecting polling.

### Scaling to millions of concurrent viewers

**Decision:** Pub/Sub partitioned by videoId: each realtime comment server subscribes only to the channels it needs.

**Why:** Kafka is rejected because it struggles with dynamic subscription patterns such as users switching between videos. Also marked acceptable: naive Pub/Sub (one channel for all comments, every server processes every comment and keeps a mapping in local memory) and a Dispatcher service (ZooKeeper; a dynamic map of which servers are responsible for which videos, which the comment service asks "which servers have viewers watching this video?").

### Viewer connection flow

**Decision:** The user opens a video, connects to any realtime comment server, an SSE connection is created and the server calls subscribe(videoId); each server keeps a local map of videoId -> SSE connections.

### Publishing only to interested servers

**Decision:** The code snippet in the diagram has the comment service read the set of servers listening to a video (redis.smembers video:{videoId}:servers) and publish the comment only to those servers (server:{serverId}:video:{videoId}).

**Why:** The snippet comments say: find out which servers listen to this video; send only to these servers.

### Comment cache

**Decision:** Cache comments by userId:videoId with a 5 minute TTL next to the comment services.

## Related fundamentals

- [Real-time updates](../patterns/real-time-updates.md) · Patterns
- [Queues and Kafka](../fundamentals/queues-and-kafka.md) · Fundamentals
- [Caching](../fundamentals/caching.md) · Fundamentals
- [Proxies and load balancing](../fundamentals/proxies-and-load-balancing.md) · Fundamentals

## Related notes

- [Instagram likes and comments](../case-studies/instagram-likes-comments.md) · Case study
- [Chat system](../case-studies/chat-system.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

← [Group Messenger](messenger-group.md) · [Solutions](README.md) · [Messenger](messenger.md) →

<!-- END GENERATED: nav -->
