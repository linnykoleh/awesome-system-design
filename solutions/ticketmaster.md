<!--
title: Design Ticketmaster
short: Ticketmaster
category: marketplaces
board: ticketmaster
patterns: distributed lock; two-phase reservation (reserve -> confirm); virtual waiting queue
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › Ticketmaster

<!-- END GENERATED: breadcrumb -->

# Design Ticketmaster

Ticket booking is a two-phase reserve -> confirm process guarded by a Redis distributed lock with a 10-minute TTL to prevent double booking, while search and event views stay fast and highly available through Elasticsearch fed by CDC, an LRU Redis cache, a CDN, and a virtual waiting queue for very popular events.

**Patterns:** API gateway · rate limiting · authentication & authorization (JWT/OAuth) · CDN · cache-aside cache · search index (inverted index) · change data capture (CDC) · distributed lock · two-phase reservation (reserve -> confirm) · virtual waiting queue · third-party payment integration (webhooks) · WebSockets · server-sent events (SSE)

[![Ticketmaster architecture diagram](../excalidraw/images/ticketmaster.png)](../excalidraw/images/ticketmaster.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Fticketmaster.excalidraw) · [Download .excalidraw](../excalidraw/ticketmaster.excalidraw)

## Functional requirements

- View an event
- Search for events
- Book tickets

## Out of scope

- Purchasing

## Non-functional requirements

- Fast search (\~200ms)
- No double booking (consistency >> availability)
- High availability for search and view events
- Read >> write (100:1)
- Scalability to handle surges for popular events

## Core entities

- Event
- Venue
- Performer
- Ticket

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `GET` | `/api/v1/event/{eventId}` | View an event | Auth: `JWT \| sessionToken (header)`<br>Returns: Event & Venue & Performer & Ticket\[\] |
| `GET` | `/api/v1/search?terms&location&type&date` | Search events | Auth: `JWT \| sessionToken (header)`<br>Returns: Events\[\] |
| `POST` | `/api/v1/booking/reserve` | Book a ticket, phase 1: reserve | Auth: `JWT \| sessionToken (header)`<br>Body: `{ ticketId }` |
| `PUT` | `/api/v1/booking/confirm` | Book a ticket, phase 2: confirm | Auth: `JWT \| sessionToken (header)`<br>Body: `{ ticketId, paymentDetails (stripe) }` |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **Event table** | id (pk) · venueId · performerId · name · description · tickets\[\] | Database (SQL/NoSQL) |
| **Venue table** | venueId · location · seatMap | Database (SQL/NoSQL) |
| **Performer table** | id · ... | Database (SQL/NoSQL) |
| **Ticket table** | id · eventId · seat · price · userId · status: available, reserved, booked | Database (SQL/NoSQL) |
| **Search index (example)** | playoff: \[event1, event2, event3\] · swift: \[event4, event5, event6\] | Text search database (ElasticSearch) |
| **Ticket lock** | {ticketId: true} with TTL 10m | Redis |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **User** | Views, searches and books events |  |
| **CDN** | Caches statics (images, js) |  |
| **API Gateway** | Routing, rate limit, auth |  |
| **Search service** | Searches events |  |
| **Text search database** | Full-text search over events, fed by CDC from the database | ElasticSearch |
| **Event service** | Serves event details |  |
| **Cache for events** | Caches events for the Event service | Redis, LRU |
| **Booking service** | Reserves and confirms tickets, calls the payment provider |  |
| **Virtual waiting queue** | Queues booking traffic for very popular events |  |
| **Ticket distributed lock** | Holds per-ticket reservations | Redis (single-threaded), TTL 10m |
| **Third party payment service** | Handles payment and calls back via callback URL | Stripe |
| **Database** | Stores events, venues, performers and tickets | SQL/NoSQL |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **User** ↔ **API Gateway**
- **User** ↔ **CDN**
- **CDN** ↔ **Search service**
- **API Gateway** ↔ **Search service**: search events
- **Search service** ↔ **Text search database**
- **Database** → **Text search database**: CDC
- **API Gateway** ↔ **Event service**: view event
- **Cache for events** ↔ **Event service**
- **Event service** ↔ **Database**
- **API Gateway** ↔ **Booking service**: reserve; confirm
- **API Gateway** → **Virtual waiting queue**
- **Virtual waiting queue** → **Booking service**
- **Booking service** ↔ **Database**
- **Booking service** ↔ **Ticket distributed lock**
- **Booking service** → **Third party payment service**: purchase
- **Third party payment service** → **Booking service**: callback url

## Deep dives & trade-offs

### No double booking

**Decision:** Two-phase booking (reserve, then confirm) with a ticket distributed lock in Redis: {ticketId: true} with TTL 10m; single-threaded Redis.

### Fast search

**Decision:** Search service backed by Elasticsearch, kept in sync from the main database by CDC.

### Read-heavy event views

**Decision:** Cache for events (Redis, LRU) in front of the Event service; CDN for statics (images, js).

### Surges for popular events

**Decision:** Virtual waiting queue in front of the Booking service.

**Why:** Used for very popular events (stated on the diagram), matching the requirement to handle surges.

### Real-time seat updates

**Decision:** Use WebSockets/SSE for real-time seat updates.

**Why:** Written as a note; no reasoning given.

### Payment

**Decision:** Booking service sends the purchase to a third-party payment service (Stripe), which responds through a callback URL.

**Why:** Shown on the diagram although purchasing is listed as out of scope.

## Related fundamentals

- [Dealing with contention](../patterns/contention.md) · Patterns
- [Scaling reads](../patterns/scaling-reads.md) · Patterns
- [Real-time updates](../patterns/real-time-updates.md) · Patterns
- [CDN](../fundamentals/cdn.md) · Fundamentals
- [Caching](../fundamentals/caching.md) · Fundamentals
- [Elasticsearch](../fundamentals/databases/elasticsearch.md) · Fundamentals
- [Locking](../fundamentals/locking.md) · Fundamentals

<!-- BEGIN GENERATED: nav -->

---

← [Online Auction](online-auction.md) · [Solutions](README.md) · [Tutoring Marketplace](tutoring-marketplace.md) →

<!-- END GENERATED: nav -->
