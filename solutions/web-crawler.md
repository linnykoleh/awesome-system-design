<!--
title: Design a Web Crawler
short: Web Crawler
category: infrastructure
board: web-crawler
patterns: message queue; dead-letter queue; retries with backoff
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › Web Crawler

<!-- END GENERATED: breadcrumb -->

# Design a Web Crawler

Crawling and parsing are split by queues: crawlers pull URLs from a frontier queue, fetch pages politely (Redis rate limiting and DNS cache), dedupe by HTML hash and store raw HTML in S3, while auto-scaled parsers extract text and new URLs, aiming to cover 10B pages in 5 days with retries, exponential backoff and a dead-letter queue.

**Patterns:** message queue · dead-letter queue · retries with backoff · deduplication / exactly-once · rate limiting · object storage · sharding / partitioning · worker pool · DNS caching · crawl depth limit (crawler traps)

[![Web Crawler architecture diagram](../excalidraw/images/web-crawler.png)](../excalidraw/images/web-crawler.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Fweb-crawler.excalidraw) · [Download .excalidraw](../excalidraw/web-crawler.excalidraw)

## Functional requirements

- Crawl the full web starting from seed URLs
- Extract text data and store it

## Non-functional requirements

- Fault tolerant
- Politeness
- Scale to 10B pages
- Efficient crawl in under 5 days

## Estimates

- 10B web pages
- 2MB per page avg.
- 5 days to scrape
- Unlimited resources

## Core entities

- Text data
- URL metadata
- Domain metadata

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `INTERFACE` | `` | Crawler interface: input is a set of seed URLs, output is the extracted text data | Body: `set of seed urls`<br>Returns: text data |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **URL table** | id · url · s3Link to HTML · lastCrawlTime · hash · depth | URL Metadata (shard by primary key) |
| **Domain table** | domain · lastCrawledTime · userAgent · disallow · crawlDelay | URL Metadata (shard by primary key) |
| **Raw HTML and text data** | raw HTML · text data | S3 |
| **Content hashes** | set of HTML hashes | Redis |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **Frontier Queue** | Holds URLs to crawl; starts with seed URLs |  |
| **Dead letter Queue** | Receives URLs on the 5th failed attempt to crawl |  |
| **Crawling Service** | Pulls a URL off the queue, fetches the webpage, hashes the HTML to avoid duplicates, enforces maxDepth 20 against traps |  |
| **DNS** | Resolves domains; round-robin across different providers |  |
| **Webpage** | The target website being fetched |  |
| **Redis (rate limiting, DNS cache)** | Rate limiting and DNS cache | Redis |
| **S3** | Stores raw HTML and text data | S3 |
| **URL Metadata** | URL and domain metadata, sharded by primary key |  |
| **Redis (set of hashes)** | Set of HTML hashes for duplicate checks | Redis |
| **Parsing queue** | Queue of S3 links to parse |  |
| **Parsing Service** | Fetches HTML from S3, extracts and saves the text, extracts URLs; scales dynamically based on the queue |  |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **Frontier Queue** → **Crawling Service**
- **Crawling Service** ↔ **Frontier Queue**: retry on failure with exponential backoff
- **Crawling Service** ↔ **DNS**
- **Crawling Service** ↔ **Webpage**
- **Crawling Service** ↔ **Redis (rate limiting, DNS cache)**: caching
- **Crawling Service** ↔ **S3**: save that html
- **Crawling Service** ↔ **URL Metadata**: update URL status
- **Crawling Service** ↔ **Redis (set of hashes)**: check for duplicates
- **Crawling Service** → **Parsing queue**: put link to S3 to parse it {url: s3Link}
- **Parsing queue** → **Parsing Service**
- **Parsing Service** → **S3**: 1\. fetch the HTML from the S3 link; 2. store the raw text
- **Parsing Service** ↔ **URL Metadata**: check if url exists
- **Parsing Service** → **Frontier Queue**: put extracted url back to the queue

## Deep dives & trade-offs

### Fault tolerance

**Decision:** Retry failed crawls with exponential backoff; move a URL to the dead-letter queue on the 5th attempt.

**Why:** Written on the diagram; tied to the fault-tolerant NFR.

### Efficiency: no repeated work

**Decision:** Don't crawl a URL that has already been crawled (check URL Metadata); don't parse a page with duplicate content (hash the HTML and check a Redis set).

**Why:** Stated under "Efficiency" on the diagram.

### Crawler traps

**Decision:** Limit crawl depth with maxDepth = 20.

**Why:** Fixes traps (stated in the Crawling Service box).

### Politeness

**Decision:** Keep per-domain robots.txt data (userAgent, disallow, crawlDelay) in the Domain table and rate-limit with Redis.

### DNS

**Decision:** Round-robin across different DNS providers plus a DNS cache in Redis.

### Separate crawl and parse stages

**Decision:** The crawler stores raw HTML in S3 and puts {url: s3Link} on a parsing queue; the Parsing Service scales dynamically based on the queue.

## Related fundamentals

- [Queues and Kafka](../fundamentals/queues-and-kafka.md) · Fundamentals
- [Caching](../fundamentals/caching.md) · Fundamentals
- [Long-running tasks](../patterns/long-running-tasks.md) · Patterns
- [Networking](../fundamentals/networking.md) · Fundamentals

## Related notes

- [Web crawler](../case-studies/web-crawler.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

← [User Data Deletion Service](delete-users-data.md) · [Solutions](README.md) · [Ad Click Aggregator](ad-click-aggregator.md) →

<!-- END GENERATED: nav -->
