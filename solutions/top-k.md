<!--
title: Design Top K Most Viewed Videos
short: Top K Most Viewed Videos
category: analytics
board: top-k
patterns: stream processing; sharding / partitioning; pre-aggregation by time window
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › Top K Most Viewed Videos

<!-- END GENERATED: breadcrumb -->

# Design Top K Most Viewed Videos

A top-K most viewed videos service where view events are aggregated and streamed through Kafka into hour, day and month view tables in a database sharded by videoId, and a cron job precomputes top-K results per time window into Redis for fast reads.

**Patterns:** API gateway · load balancer · rate limiting · authentication & authorization (JWT/OAuth) · event streaming (Kafka) · stream processing · sharding / partitioning · scheduler / delayed jobs · precomputed results cache (Redis, TTL) · pre-aggregation by time window

[![Top K Most Viewed Videos architecture diagram](../excalidraw/images/top-k.png)](../excalidraw/images/top-k.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Ftop-k.excalidraw) · [Download .excalidraw](../excalidraw/top-k.excalidraw)

## Functional requirements

- Top K most viewed videos of all time
- Top K most viewed videos over the last month, week, day or hour

## Non-functional requirements

- Availability >> consistency for top K
- 1 minute between when a view event happens and when it is tabulated in top K
- Low latency for reads (\~500ms)
- Low latency for writes (\~100ms)

## Estimates

- Billions of videos
- Hundreds of thousands of views per second

## Core entities

- Video: {videoId, views}
- View
- TimeWindow

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `GET` | `/api/v1/views/top?window={}&k={}` | Top K most viewed videos over the last month, week, day or hour | Auth: `JWT \| userToken`<br>Returns: Video\[\] |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **VideoViews {Hour, Day, Month} table** | videoId · views · timestamp | Database (sharded by videoId) |
| **Top K cache** | key: window: {timestamp} · TTL 30 days | Cache (Redis) |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **User** | Watches videos and reads top K lists |  |
| **API Gateway** | Load balancing, rate limiting, auth |  |
| **View service** | Receives view + 1 events, aggregates them by time (in its own cache, or with Flink) and streams them to Kafka | Flink (named as an option) |
| **VideoViews** | Stream of video view events | Kafka |
| **View consumers** | Consume view events and write counts to the database |  |
| **Database** | Stores view counts per hour, day and month; sharded by videoId |  |
| **Top cron job** | Reads counts from the database and writes top K results to the cache |  |
| **Cache** | Holds top K results per time window with a 30 day TTL | Redis |
| **Top K service** | Serves top K requests from the cache and the database |  |

### Flows

<sub>→ one way · ↔ both ways · ⇢ dashed line in the diagram</sub>

- **User** ↔ **API Gateway**
- **API Gateway** ↔ **View service**: view + 1
- **View service** ⇢ **VideoViews**: stream
- **VideoViews** ⇢ **View consumers**
- **View consumers** ⇢ **Database**
- **API Gateway** ↔ **Top K service**
- **Top K service** ↔ **Database**
- **Top K service** ↔ **Cache**
- **Top cron job** ↔ **Database**
- **Top cron job** ↔ **Cache**

## Deep dives & trade-offs

### Write path

**Decision:** Aggregate views by time in the view service (its own cache, or Flink) before streaming them to Kafka; view consumers write counts to the database.

### Storage by time window

**Decision:** Separate VideoViews tables per hour, day and month (videoId, views, timestamp) in a database sharded by videoId.

### Precomputed top K

**Decision:** A cron job computes top K results and stores them in Redis keyed by window timestamp with a 30 day TTL; the top K service reads the cache and the database.

## Related fundamentals

- [Queues and Kafka](../fundamentals/queues-and-kafka.md) · Fundamentals
- [Caching](../fundamentals/caching.md) · Fundamentals
- [Scaling writes](../patterns/scaling-writes.md) · Patterns
- [Scaling reads](../patterns/scaling-reads.md) · Patterns
- [Proxies and load balancing](../fundamentals/proxies-and-load-balancing.md) · Fundamentals

## Related notes

- [Top K problem](../case-studies/top-k.md) · Case study
- [Video view counter](../case-studies/video-view-counter.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

← [Post Search](post-search.md) · [Solutions](README.md) · [Yelp](yelp.md) →

<!-- END GENERATED: nav -->
