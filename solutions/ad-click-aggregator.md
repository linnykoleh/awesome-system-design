<!--
title: Design an Ad Click Aggregator
short: Ad Click Aggregator
category: analytics
board: ad-click-aggregator
patterns: stream processing; batch processing (MapReduce); deduplication
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › Ad Click Aggregator

<!-- END GENERATED: breadcrumb -->

# Design an Ad Click Aggregator

> [!NOTE]
> Source: the problem framing and the design follow Hello Interview, [Ad Click Aggregator problem breakdown](https://www.hellointerview.com/learn/system-design/problem-breakdowns/ad-click-aggregator) by Evan King.

Redirects ad clicks synchronously while de-duplicating them with signed impression IDs, streams click events through an adsId-sharded queue into Flink for 1-minute aggregates in an OLAP database, and runs a daily Spark batch job over raw events in S3 feeding a reconciliation worker.

**Patterns:** API gateway · load balancer · rate limiting · authentication & authorization · event streaming · sharding / partitioning · stream processing · batch processing (MapReduce) · scheduler / delayed jobs · deduplication · object storage

[![Ad Click Aggregator architecture diagram](../excalidraw/images/ad-click-aggregator.png)](../excalidraw/images/ad-click-aggregator.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Fad-click-aggregator.excalidraw) · [Download .excalidraw](../excalidraw/ad-click-aggregator.excalidraw)

## Functional requirements

- Users click an ad and get redirected to the advertiser's website
- Advertisers can query click metrics over time with 1-minute minimum granularity

## Out of scope

- Ad targeting & serving
- Cross-device tracking
- Integration with offline channels

## Non-functional requirements

- Scalable to support peak 10K clicks per second
- Low-latency analytics queries (&lt; 1s)
- Fault tolerance
- Data integrity (do not lose clicks)
- As real-time as possible
- Idempotency of ad clicks

## Estimates

- 10M ads at any given time
- 10K ad clicks per second at peak

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **Ads table** | adsId · redirectUrl · metadata | Ads DB (SQL/NoSQL) |
| **Aggregated clicks** | adsId · minute · total clicks · advertiserId | OLAP DB |
| **Aggregate record example (Flink output)** | adsId: 1 · minute: 45 · count: 12 | OLAP DB |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **User Browser** | Clicks ads and follows the redirect |  |
| **Advertiser Browser** | Queries click metrics |  |
| **API gateway** | Single entry point: load balancing, rate limiting, auth |  |
| **Ads Placement Service** | Gets ads from the Ads DB; generates an ad impression ID to avoid duplicates and signs it with a private key |  |
| **Click Processor Service** | Handles a click: looks up the redirect URL, returns a 302 redirect, saves the impression ID to the cache and publishes the click to the queue |  |
| **Ads DB** | Stores ads (adsId, redirectUrl, metadata) | SQL/NoSQL |
| **Cache** | Checks whether an impression ID already exists |  |
| **Queue (event stream)** | Click event stream, sharded by adsId |  |
| **Flink (stream aggregation)** | Aggregates clicks in 1-minute windows, flushing every 10 seconds, into the OLAP DB | Flink |
| **S3** | Stores raw click events from the queue | S3 |
| **Cron scheduler** | Runs the Spark jobs daily |  |
| **Spark (Map-reduce job)** | Daily batch job over the raw events | Spark |
| **Reconciliation worker** | Takes the Spark job output and writes to the OLAP DB |  |
| **OLAP DB** | Stores aggregated clicks per ad per minute |  |
| **Query Service** | Serves advertiser queries from aggregated data by minute |  |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **User Browser** ↔ **API gateway**
- **Advertiser Browser** ↔ **API gateway**
- **API gateway** ↔ **Ads Placement Service**
- **Ads Placement Service** ↔ **Ads DB**: getAds()
- **API gateway** ↔ **Click Processor Service**: 302 redirect
- **Click Processor Service** ↔ **Ads DB**: getRedirectId(adsId)
- **Click Processor Service** → **Cache**: save impression id
- **Click Processor Service** → **Queue (event stream)**
- **Queue (event stream)** → **Flink (stream aggregation)**
- **Flink (stream aggregation)** → **OLAP DB**
- **Queue (event stream)** → **S3**
- **Cron scheduler** → **Spark (Map-reduce job)**: day
- **Spark (Map-reduce job)** → **S3**
- **Spark (Map-reduce job)** → **Reconciliation worker**
- **Reconciliation worker** → **OLAP DB**
- **OLAP DB** → **Query Service**: get aggregated data by minute
- **API gateway** ↔ **Query Service**

## Deep dives & trade-offs

### Click de-duplication

**Decision:** An ad impression ID is generated per impression; the Click Processor saves it to a cache that checks whether it already exists.

**Why:** Written on the diagram: "generate ads impression id to avoid duplicates".

### Signed impression IDs

**Decision:** The impression ID is signed with a private key.

### Redirect path

**Decision:** The Click Processor looks up the redirect URL via getRedirectId(adsId) and answers with a 302 redirect.

### Real-time aggregation

**Decision:** Click events go to a queue sharded by adsId and are aggregated by Flink in 1-minute windows with a 10-second flush interval into an OLAP DB.

### Batch reconciliation

**Decision:** Raw events from the queue are stored in S3; a cron scheduler runs a daily Spark map-reduce job whose output goes through a reconciliation worker into the OLAP DB.

### Analytics queries

**Decision:** The Query Service reads pre-aggregated data by minute from the OLAP DB.

## Related fundamentals

- [Interview framework](../playbook/framework.md) · Interview playbook
- [Queues and Kafka](../fundamentals/queues-and-kafka.md) · Fundamentals
- [Caching](../fundamentals/caching.md) · Fundamentals
- [Proxies and load balancing](../fundamentals/proxies-and-load-balancing.md) · Fundamentals
- [Scaling writes](../patterns/scaling-writes.md) · Patterns

## Related notes

- [Video view counter](../case-studies/video-view-counter.md) · Case study
- [Top K problem](../case-studies/top-k.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

← [Web Crawler](web-crawler.md) · [Solutions](README.md) · [Distributed Logging System](logging-system.md) →

<!-- END GENERATED: nav -->
