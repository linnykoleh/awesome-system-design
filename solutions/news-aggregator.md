<!--
title: Design a News Aggregator
short: News Aggregator
category: social
board: news-aggregator
patterns: change data capture (CDC); worker pool; cursor-based pagination
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › News Aggregator

<!-- END GENERATED: breadcrumb -->

# Design a News Aggregator

Serves an infinitely scrolling, regional feed of articles from thousands of publishers in under 200 ms by collecting articles with priority-tiered pollers, pushing changes by CDC to workers that precompute feeds in a Redis sorted set, and paginating by monotonically increasing article ID.

**Patterns:** API gateway · load balancer · rate limiting · authentication & authorization (JWT/OAuth) · change data capture (CDC) · message queue · worker pool · consistent hashing · sharding / partitioning · read replicas · replication & failover · object storage · CDN · WebSockets · scheduler / delayed jobs · cursor-based pagination

[![News Aggregator architecture diagram](../excalidraw/images/news-aggregator.png)](../excalidraw/images/news-aggregator.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Fnews-aggregator.excalidraw) · [Download .excalidraw](../excalidraw/news-aggregator.excalidraw)

## Functional requirements

- Users should be able to view an aggregated feed of news articles from thousands of source publishers all over the world
- Users should be able to scroll through the feed "infinitely"
- Users should be able to click on articles and be redirected to the publisher's website to read the full content

## Out of scope

- Users should be able to customize their feed based on interests
- Users should be able to save articles for later reading
- Users should be able to share articles on social media platforms

## Non-functional requirements

- System should prioritize availability over consistency (CAP theorem)
- System should be scalable to handle 100 million daily active users with spikes up to 500 million
- System should have low latency feed load times (&lt; 200 ms)

## Estimates

- 100M DAU with spikes up to 500M

## Core entities

- Article
- Publisher
- User

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `GET` | `/api/v1/feed?page={page}&limit={limit}&region={region}` | View the aggregated feed of news articles | Auth: `JWT`<br>Returns: Article\[\] |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **Article** | id · title · summary · thumbnailUrl · publishDate · url | Database |
| **Publisher** | id · name · url · rssFeedUrl · lastScraped | Database |
| **Pre-computed feed** |  | Redis sorted set |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **Client** | Reads the feed and requests thumbnails from the CDN |  |
| **API Gateway** | Load balancing, rate limiting, auth |  |
| **Feed service** | Stateless; reads cached feeds from Redis and data from the database |  |
| **Redis** | Pre-computed feeds as sorted sets, sharded by consistent hashing with replicas | Redis (sorted set) |
| **Feed generation workers** | Consume database changes and write pre-computed feeds to Redis |  |
| **Database** | Stores collected articles, publishers and metadata |  |
| **Data collection service** | Polls publisher RSS feeds every 3-6 hours; contains high (5m polling), mid (30m) and low (2h) priority collection services |  |
| **External RSS publishers** | Thousands of news sources worldwide that provide content via RSS feeds or APIs |  |
| **External publishers websites** | Collected by web scraping |  |
| **External publishers via WebSockets** | Collected over WebSocket |  |
| **Blob storage** | Stores article thumbnails | S3 |
| **CDN** | Serves thumbnails to clients | CloudFront |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **Client** ↔ **API Gateway**
- **API Gateway** ↔ **Feed service**
- **Feed service** ↔ **Redis**: Read cached feed
- **Feed service** ↔ **Database**
- **Database** → **Feed generation workers**: CDC (Message queue)
- **Feed generation workers** → **Redis**
- **Data collection service** ↔ **External RSS publishers**: Query via RSS
- **Data collection service** ↔ **External publishers websites**: Web scraping
- **Data collection service** ↔ **External publishers via WebSockets**: Websocket
- **Data collection service** ↔ **Database**: Stores collected articles, publishers, and metadata
- **Data collection service** ↔ **Blob storage**: Stores thumbnails for the articles
- **Blob storage** ↔ **CDN**
- **CDN** ↔ **Client**: request thumbnails

## Deep dives & trade-offs

### Pagination consistency and efficiency

**Decision:** Rejected: timestamp-based cursors (WHERE published\_at &lt; cursor\_timestamp ORDER BY published\_at DESC LIMIT 20). Chosen: monotonically increasing article ID (WHERE article\_id &lt; cursor\_id ORDER BY article\_id DESC LIMIT 20), using ULID or database auto-increment

**Why:** Multiple articles can have identical timestamps, so a timestamp cursor might miss articles that share the exact same timestamp.

### Traffic spikes during breaking news

**Decision:** Deploy infrastructure close to users in each region

**Why:** The vast majority of traffic focuses on regional content: Americans want US news, Europeans want EU news.

### Scaling the feed cache

**Decision:** Use consistent hashing to shard the data across multiple Redis instances; give each instance a replica or two

**Why:** Replicas handle the read load and failover.

### Feed precomputation

**Decision:** Database changes go by CDC (message queue) to feed generation workers that write pre-computed feeds into a Redis sorted set; the stateless feed service reads the cached feed

### Content collection

**Decision:** Collection services by priority: high (5m polling), mid (30m), low (2h); plus RSS, web scraping and WebSocket sources; the service box also says 'polls publisher RSS feeds every 3-6 hours'

### Thumbnails

**Decision:** Thumbnails stored in S3 and served to clients through CloudFront

## Related fundamentals

- [Interview framework](../playbook/framework.md) · Interview playbook
- [Consistent hashing](../fundamentals/consistent-hashing.md) · Fundamentals
- [Caching](../fundamentals/caching.md) · Fundamentals
- [CDN](../fundamentals/cdn.md) · Fundamentals
- [Queues and Kafka](../fundamentals/queues-and-kafka.md) · Fundamentals
- [Scaling reads](../patterns/scaling-reads.md) · Patterns

## Related notes

- [News feed system](../case-studies/news-feed.md) · Case study
- [Web crawler](../case-studies/web-crawler.md) · Case study
- [Reddit home feed](../case-studies/reddit-feed.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

← [Instagram](instagram.md) · [Solutions](README.md) · [News Feed](news-feed.md) →

<!-- END GENERATED: nav -->
