<!--
title: Design a URL Shortener
short: URL Shortener
category: infrastructure
board: url-shortener
patterns: global counter with base62 encoding; read-through cache (LRU); read replicas
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › URL Shortener

<!-- END GENERATED: breadcrumb -->

# Design a URL Shortener

A read-heavy URL shortener that creates unique short codes from a Redis INCR global counter encoded in base62 and serves redirects through a CDN, an LRU Redis cache and SQL read replicas.

**Patterns:** CDN · API gateway · load balancer · rate limiting · read replicas · sharding / partitioning · read-through cache (LRU) · global counter with base62 encoding

[![URL Shortener architecture diagram](../excalidraw/images/url-shortener.png)](../excalidraw/images/url-shortener.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Furl-shortener.excalidraw) · [Download .excalidraw](../excalidraw/url-shortener.excalidraw)

## Functional requirements

- Users should be able to get a short URL for a long URL
- Users should be redirected by a short URL

## Out of scope

- Auth

## Non-functional requirements

- Low latency on redirection (&lt;= 200ms)
- High availability >> strong consistency
- 100M DAU
- 1B users overall
- Ensure uniqueness of short URLs
- 100:1 read to write ratio
- Durable: do not lose URLs

## Estimates

- 100M DAU = 10^8
- Seconds in a day = 10^5
- 10^8 / 10^5 = 10^3 = 1000 rps; 10k-100k rps at peak
- 8 + 100 + 100 + 100 + 8 = \~500 bytes \* 1B = 500 GB of storage

## Core entities

- User
- ShortUrl
- LongUrl

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `POST` | `/api/v1/urls` | Get a short URL for a long URL | Auth: `userId \| token`<br>Body: `{ longUrl, alias?, expirationTime? }`<br>Returns: shortUrl |
| `GET` | `/{shortUrl}` | Redirect by short URL | Auth: `userId \| token`<br>Returns: Redirect to longUrl (301, 302) |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **User table** | id (pk) · name · email · ... | SQL DB (Master DB / Slave DB) |
| **Url table** | short url (pk) · long url · userId · createdTime · alias? · expirationTime? | SQL DB (Master DB / Slave DB) |
| **Short URL cache** | key: shortUrl · value: longUrl | Redis (LRU, read through) |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **User** | Client calling the RESTful API |  |
| **CDN** | Distributes URLs globally |  |
| **API Gateway** | Auth, rate limiting, load balancing |  |
| **Url shortener service (stateless)** | Creates short URLs (getShortUrl(long)) and redirects (redirect(short)) |  |
| **Redis** | Caches shortened URLs and holds the global counter | Redis (INCR, single threaded) |
| **Master DB** | Takes writes |  |
| **Slave DB** | Serves reads |  |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **User** ↔ **CDN**: use CDN for distribution of URLs globally
- **CDN** ↔ **API Gateway**
- **User** ↔ **API Gateway**: RESTful
- **API Gateway** ↔ **Url shortener service**: getShortUrl(long), redirect(short)
- **Redis** ↔ **Url shortener service**: cache urls(), get counter()
- **Url shortener service** ↔ **Master DB**: write
- **Url shortener service** ↔ **Slave DB**: read
- **Master DB** ↔ **Slave DB**

## Deep dives & trade-offs

### Short URL uniqueness

**Decision:** Use a global counter in Redis (INCR, single threaded) and base62-encode it. Rejected: a prefix of the long URL, random 6-char generation (base62, 62^6 = 56B URLs) and hashing the long URL (hashCode(url)).

**Why:** Each rejected option needs an additional DB read on collision; the counter has none. Downside noted: counter values are predictable, which is bad for security.

### Caching

**Decision:** Cache shortened URLs in Redis with LRU eviction and read-through (key shortUrl, value longUrl).

### Read/write split

**Decision:** Writes go to the Master DB, reads to replicated Slave DBs.

### Sharding

**Decision:** Shard by short URL.

### Indexing

**Decision:** Index the SQL DB; a B-tree index gives O(log n) lookups and a hash index O(1).

**Why:** Lookup complexity of each index type, as written; which one is chosen is not stated.

### Global distribution

**Decision:** Use a CDN for distributing URLs globally.

## Related fundamentals

- [CDN](../fundamentals/cdn.md) · Fundamentals
- [Caching](../fundamentals/caching.md) · Fundamentals
- [SQL databases](../fundamentals/databases/sql.md) · Fundamentals
- [Proxies and load balancing](../fundamentals/proxies-and-load-balancing.md) · Fundamentals
- [Scaling reads](../patterns/scaling-reads.md) · Patterns
- [Consistent hashing](../fundamentals/consistent-hashing.md) · Fundamentals

## Related notes

- [URL shortener](../case-studies/url-shortener.md) · Case study
- [URL shortener: questions](../case-studies/url-shortener-questions.md) · Case study
- [Unique ID generator](../case-studies/unique-id-generator.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

← [Rate Limiter](rate-limiter.md) · [Solutions](README.md) · [User Data Deletion Service](delete-users-data.md) →

<!-- END GENERATED: nav -->
