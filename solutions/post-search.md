<!--
title: Design Post Search
short: Post Search
category: analytics
board: post-search
patterns: search index (inverted index); change data capture (CDC); hot/cold storage tiering
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › Post Search

<!-- END GENERATED: breadcrumb -->

# Design Post Search

Builds keyword search over posts without off-the-shelf search engines: post and like changes flow via CDC into Kafka, an ingestion service maintains a keyword-partitioned inverted index in Redis with like-sorted and time-sorted post lists, and the search service adds a 10-minute cache and cold storage for unpopular posts.

**Patterns:** CDN · API gateway · load balancer · rate limiting · authentication & authorization (JWT/OAuth) · search index (inverted index) · change data capture (CDC) · event streaming (Kafka) · sharding / partitioning · cache-aside cache · object storage · write batching · hot/cold storage tiering

[![Post Search architecture diagram](../excalidraw/images/post-search.png)](../excalidraw/images/post-search.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Fpost-search.excalidraw) · [Download .excalidraw](../excalidraw/post-search.excalidraw)

## Functional requirements

- Users should be able to create posts
- Users should be able to like posts
- Users should be able to search posts by keyword, sorted by likes or time

## Out of scope

- Constraint: no Elasticsearch, Postgres full-text or other off-the-shelf search functionality

## Non-functional requirements

- Availability >> consistency (high availability over strong consistency)
- Low latency on search (\~500ms)
- High throughput for searches
- Low latency on creating and liking posts (\~100ms)
- Eventual consistency: new posts appear in search within 1 min

## Estimates

- Users: 1B
- Writes: 10k posts per second
- Writes: 100k likes per second
- Reads: 10k searches per second
- 1:10 write to read ratio
- Posts: 1B \* 365 \* 10 years = 3.6 trillion
- Storage: 3.6 trillion \* 1 KB = 3.6 PB

## Core entities

- User
- Post
- Like

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `POST` | `/api/v1/posts` | Create a post | Auth: `JWT \| userToken`<br>Body: `{ content }`<br>Returns: 200 \| 500, Post |
| `PUT` | `/api/v1/posts/{postId}/likes` | Like a post | Auth: `JWT \| userToken`<br>Returns: 200 \| 404 \| 500 |
| `GET` | `/api/v1/posts?terms={}&sort={like\|time}&startTime={}&endTime={}&pageSize={}&pageNum={}` | Search posts | Auth: `JWT \| userToken`<br>Returns: 200 \| 500, Post\[\] |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **Post table** | id · content · authorId · createdAt | Post Database |
| **Like table** | postId · likeId · createdAt | Like Database |
| **Inverted index** | like:{keyword} -> PostId\[\] · time:{keyword} -> PostId\[\] | Inverted Search index (Redis), partitioned by keyword |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **User** | Creates, likes and searches posts |  |
| **CDN** | Caches responses close to users (edges, origin) |  |
| **API Gateway** | Load balancer, rate limiting, auth |  |
| **Search service** | Serves keyword searches from the inverted index |  |
| **Cache (Redis)** | Search cache with TTL 10m | Redis |
| **Cold storage (S3)** | Holds not-popular posts | S3 |
| **Inverted Search index (Redis)** | Inverted index partitioned by keyword | Redis |
| **Ingestion service** | Polls the queue and updates the inverted index |  |
| **Post service** | Creates posts |  |
| **Post Database** | Stores posts; emits CDC |  |
| **Likes service** | Records likes; batches likes before writing to the DB |  |
| **Like Database** | Stores likes; emits CDC |  |
| **Queue (Kafka)** | Carries CDC events from the post and like databases | Kafka |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **User** ↔ **CDN**
- **CDN** ↔ **API Gateway**
- **API Gateway** ↔ **Search service**
- **API Gateway** ↔ **Post service**
- **API Gateway** ↔ **Likes service**
- **Search service** ↔ **Cache (Redis)**
- **Search service** ↔ **Cold storage (S3)**: put not popular Posts
- **Search service** ↔ **Inverted Search index (Redis)**
- **Post service** ↔ **Post Database**
- **Likes service** ↔ **Like Database**
- **Post Database** ↔ **Queue (Kafka)**: CDC
- **Like Database** ↔ **Queue (Kafka)**: CDC
- **Queue (Kafka)** → **Ingestion service**: polling
- **Ingestion service** ↔ **Inverted Search index (Redis)**

## Deep dives & trade-offs

### Custom inverted index

**Decision:** An inverted index in Redis keeps two lists per keyword: like:{keyword} -> PostId\[\] and time:{keyword} -> PostId\[\].

**Why:** Written constraint forbids off-the-shelf search; the two lists match the requirement to sort results by likes or by time.

### Index updates via CDC

**Decision:** Post and Like databases publish CDC events to Kafka; the ingestion service polls Kafka and updates the index.

### Index partitioning

**Decision:** The inverted index is partitioned by keyword.

### Like write batching

**Decision:** The Likes service batches likes before writing to the DB.

### Caching and cold storage

**Decision:** Search results go through a Redis cache with a 10-minute TTL; not-popular posts are put in cold storage (S3); a CDN caches responses close to users.

## Related fundamentals

- [Elasticsearch](../fundamentals/databases/elasticsearch.md) · Fundamentals
- [Caching](../fundamentals/caching.md) · Fundamentals
- [Queues and Kafka](../fundamentals/queues-and-kafka.md) · Fundamentals
- [CDN](../fundamentals/cdn.md) · Fundamentals
- [Scaling writes](../patterns/scaling-writes.md) · Patterns
- [Scaling reads](../patterns/scaling-reads.md) · Patterns

## Related notes

- [Search autocomplete](../case-studies/search-autocomplete.md) · Case study
- [Instagram likes and comments](../case-studies/instagram-likes-comments.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

← [Metrics Monitoring System](metrics-monitoring.md) · [Solutions](README.md) · [Top K Most Viewed Videos](top-k.md) →

<!-- END GENERATED: nav -->
