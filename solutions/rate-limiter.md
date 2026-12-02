<!--
title: Design a Rate Limiter
short: Rate Limiter
category: infrastructure
board: rate-limiter
patterns: rate limiting; consistent hashing; atomic read-modify-write with Lua scripts
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › Rate Limiter

<!-- END GENERATED: breadcrumb -->

# Design a Rate Limiter

> [!NOTE]
> Source: the problem framing and much of the design follow Hello Interview, [Distributed Rate Limiter problem breakdown](https://www.hellointerview.com/learn/system-design/problem-breakdowns/distributed-rate-limiter); the pasted fixed window, sliding window and token bucket figures are from that breakdown.

Checks configurable per-client limits, with targets of 1M rps and about 10 ms per check, using a token-bucket rate limiter inside the API gateway, backed by 20 Redis instances sharded with consistent hashing and updated atomically with Lua scripts.

**Patterns:** rate limiting · API gateway · load balancer · authentication & authorization · consistent hashing · sharding / partitioning · atomic read-modify-write with Lua scripts · distributed configuration (Zookeeper/etcd)

[![Rate Limiter architecture diagram](../excalidraw/images/rate-limiter.png)](../excalidraw/images/rate-limiter.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Frate-limiter.excalidraw) · [Download .excalidraw](../excalidraw/rate-limiter.excalidraw)

> [!NOTE]
> This board includes pasted third-party illustrations or screenshots; they are not covered by this repository's license.

## Functional requirements

- Identify users by id, IP, API key
- Limit requests based on configurable rules
- Return proper error headers and status codes

## Non-functional requirements

- Availability >> consistency
- Low latency rate limit checks (\~10 ms)
- Scalability up to 1M rps

## Estimates

- 100M DAU
- 1M rps
- One Redis server supports 50K rps
- 50K \* 20 instances = 1M rps

## Core entities

- Request
- Client (IP, userId, API key)
- Rules

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `INTERNAL` | `isRequestAllowed(clientId, rulesId)` | System interface called for each request | Returns: {passes: boolean, remaining: number, resetTime: timestamp} |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **Token bucket** | tokens · last\_refill\_time | Redis (20 instances), sharded by consistent hashing |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **Client** | Sends requests; gets 429 when limited |  |
| **API gateway** | Load balancing, auth, rate limiting |  |
| **Rate limiter** | Runs inside the API gateway |  |
| **Microservice 1-3** | Backend services behind the gateway |  |
| **Redis** | Bucket state; 20 instances | Redis |
| **Zookeeper/etcd** | Distributed configuration management for rate limit rules | Zookeeper/etcd |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **Client** ↔ **API gateway**: 429
- **API gateway** ↔ **Microservice 1**
- **API gateway** ↔ **Microservice 2**
- **API gateway** ↔ **Microservice 3**
- **Rate limiter** ↔ **Redis**: use TCP to avoid HTTP overhead
- **Rate limiter** ↔ **Zookeeper/etcd**: used for dynamic rules configuration (push based)
- **api gateway A** ↔ **Redis**
- **api gateway B** ↔ **Redis**

## Deep dives & trade-offs

### Where the rate limiter lives

**Decision:** On the API gateway. Rejected: on the microservice server; a global rate limiter

**Why:** On the microservice server it is not distributed; a global rate limiter adds a network call.

### Identifying clients

**Decision:** Options: id, IP address, API key, hybrid

### Algorithm

**Decision:** Fixed window counter, sliding window log and token bucket are compared; the flow fetches tokens and last\_refill\_time, adds tokens, passes if tokens > 0 and updates the bucket, i.e. a token bucket

### High availability and fault tolerance

**Decision:** Options: fail open (allow all requests as if rate limiting was disabled) or fail close (reject all with HTTP 503 or 429)

### Latency overhead

**Decision:** Connection pooling (reuse TCP connections); geographic distribution, deploying rate limiting infrastructure close to users

**Why:** Geographic distribution provides the biggest latency wins.

### Redis sharding

**Decision:** Consistent hashing: hash user ID for authenticated users, IP address for anonymous users, the API key for API key requests

**Why:** One Redis server supports 50K rps, so 20 instances give 1M rps.

### Race conditions

**Decision:** Read and write-back to Redis run atomically via Lua scripting

**Why:** Two gateways updating the same bucket cause a race condition and a read-after-write problem.

### Response headers

**Decision:** With 429 return X-RateLimit-Limit, X-RateLimit-Remaining and X-RateLimit-Reset (Unix timestamp)

### Rule configuration

**Decision:** Rules stored in Zookeeper/etcd and pushed to the rate limiter

**Why:** Used for dynamic rules configuration.

## Related fundamentals

- [Interview framework](../playbook/framework.md) · Interview playbook
- [Consistent hashing](../fundamentals/consistent-hashing.md) · Fundamentals
- [Proxies and load balancing](../fundamentals/proxies-and-load-balancing.md) · Fundamentals
- [DDoS attacks](../fundamentals/ddos.md) · Fundamentals
- [Locking](../fundamentals/locking.md) · Fundamentals
- [Dealing with contention](../patterns/contention.md) · Patterns

## Related notes

- [Rate limiter #1](../case-studies/rate-limiter-1.md) · Case study
- [Rate limiter #2](../case-studies/rate-limiter-2.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

← [Payment System](payment-system.md) · [Solutions](README.md) · [URL Shortener](url-shortener.md) →

<!-- END GENERATED: nav -->
