<!--
title: Design an IP Access Control Gateway
short: IP Access Control Gateway
category: infrastructure
board: ip-access-control-gateway
patterns: cache-aside cache; distributed lock; cache warming and refresh-ahead
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › IP Access Control Gateway

<!-- END GENERATED: breadcrumb -->

# Design an IP Access Control Gateway

A gateway-side IP checker that blocks government-banned IPs with HTTP 403 and keeps latency low by caching each IP verdict in replicated Redis for 5 hours, pre-warming and refreshing it asynchronously.

**Context:** Government provides an API to check the IP. A social media company operates in many countries; a country's policy forces every business to check every IP address against a government-provided list of banned addresses. If banned, do not allow processing; if OK, allow.

**Patterns:** API gateway · load balancer · rate limiting · authentication & authorization (JWT/OAuth) · cache-aside cache · distributed lock · replication & failover · cache warming and refresh-ahead

[![IP Access Control Gateway architecture diagram](../excalidraw/images/ip-access-control-gateway.png)](../excalidraw/images/ip-access-control-gateway.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Fip-access-control-gateway.excalidraw) · [Download .excalidraw](../excalidraw/ip-access-control-gateway.excalidraw)

## Functional requirements

- Check every IP before processing
- Return HTTP 403 when the check fails

## Out of scope

- Collecting statistics on bad IPs

## Non-functional requirements

- 1M DAU
- SLA: p50 100ms, p90 1s, p99 30s
- Cache fetched IPs for 5h

## Estimates

- 1M \* 100 requests = 100M rps (as written; the next line treats it as requests per day)
- 10^8 / 10^5 = 10^3 RPS \* 100 peak = 10^5 rps at peak
- 100 bytes \* 100M = 10B = 10G RAM for the cache

## Core entities

- Request (IP)

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `call` | `isIPAllowed(ip)` | Check every IP before processing (data flow between the IP checker and the government third party) | Body: `ip`<br>Returns: bool |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **IP verdict cache** | key: IP · value: true \| false · TTL: 5H | Redis |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **User** | Sends requests; receives 403 when the IP is banned |  |
| **API Gateway** | Load balancing, auth, rate limiting; hosts the IP checker |  |
| **IP checker** | Checks every request IP before it is processed (inside the API Gateway) |  |
| **Internal System** | Processes allowed requests |  |
| **Government third party** | Provides the API that says whether an IP is allowed | isIPAllowed() -> bool |
| **Redis (distributed lock)** | Replicated cache of IP verdicts with 5H TTL | Redis |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **User** ↔ **API Gateway**: 403 on a banned IP
- **API Gateway** ↔ **Internal System**
- **IP checker** ↔ **Government third party**: isIPAllowed() -> bool
- **IP checker** ↔ **Redis (distributed lock)**

## Deep dives & trade-offs

### Caching verdicts

**Decision:** Cache each fetched IP verdict in Redis (key IP, value true/false) with a 5H TTL.

### Preparation beforehand

**Decision:** Populate the cache in advance: a job fills it from the access log, the restricted IP list is requested from the third party, and the list of IPs is collected.

### Refresh before expiry

**Decision:** Check an IP again before its 5H TTL ends and update the cache asynchronously.

### Cache availability

**Decision:** The cache should be replicated.

### Distributed lock

**Decision:** Redis is labelled as a distributed lock.

## Related fundamentals

- [Caching](../fundamentals/caching.md) · Fundamentals
- [Locking](../fundamentals/locking.md) · Fundamentals
- [Security](../fundamentals/security.md) · Fundamentals
- [Proxies and load balancing](../fundamentals/proxies-and-load-balancing.md) · Fundamentals
- [Interview framework](../playbook/framework.md) · Interview playbook

## Related notes

- [Rate limiter #1](../case-studies/rate-limiter-1.md) · Case study
- [Rate limiter #2](../case-studies/rate-limiter-2.md) · Case study
- [Distributed cache](../case-studies/distributed-cache.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

← [Distributed Cache](distributed-cache.md) · [Solutions](README.md) · [Job Scheduler](job-scheduler-service.md) →

<!-- END GENERATED: nav -->
