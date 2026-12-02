<!--
title: Design a Tutoring Marketplace
short: Tutoring Marketplace
category: marketplaces
board: tutoring_marketplace
patterns: two-phase reservation (reserve -> confirm); saga; transactional outbox
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › Tutoring Marketplace

<!-- END GENERATED: breadcrumb -->

# Design a Tutoring Marketplace

Learners search a ranked list of tutors (Elasticsearch candidates re-ranked with precomputed ML scores) and book lessons with no double booking, using materialized slot rows, a conditional UPDATE that puts slots on a time-limited hold, and a payment saga confirmed by signed webhooks, with an outbox feeding an event queue for indexing, notifications and the classroom.

**Patterns:** CDN · API gateway · load balancer · rate limiting · authentication & authorization (JWT/OAuth) · search index (inverted index) · cache-aside cache · cache stampede protection · read replicas · transactional outbox · change data capture (CDC) · event streaming (Kafka) · sharding / partitioning · saga · idempotency keys · two-phase reservation (reserve -> confirm) · optimistic concurrency control · scheduler / delayed jobs · third-party payment integration (webhooks) · WebSockets · presence / heartbeats · object storage · pre-signed URLs · materialized time slots · WebRTC via third-party SFU

[![Tutoring Marketplace architecture diagram](../excalidraw/images/tutoring_marketplace.png)](../excalidraw/images/tutoring_marketplace.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Ftutoring_marketplace.excalidraw) · [Download .excalidraw](../excalidraw/tutoring_marketplace.excalidraw)

## Functional requirements

- Learner / tutor view upcoming and past lessons
- Tutor manages weekly availability
- Learner searches tutors (language, price, country, availability in own timezone) -> ranked list
- Learner views tutor profile & free slots
- Learner books a lesson (trial / regular) -> pays -> confirmed
- Learner cancels a lesson

## Out of scope

- Auth, messaging, reviews, tutor payouts, subscriptions
- Reschedule = cancel + new lesson booking
- Classroom (live lesson) - sketched separately as a follow-up

## Non-functional requirements

- Search: 300ms, highly available >> consistent (eventual, seconds)
- Lesson booking: NO double booking, consistency >> availability
- Durable lesson bookings & payments (never lose a lesson)
- Security: authz per resource, PII, PCI via provider

## Estimates

- 150k tutors, \~1M DAU learners, 180 countries
- Read >> write: \~10:1 (search vs booking)
- Scale for peaks (promo, Jan/Sep): 10x bursts
- Day = 10^5 s
- Search: 1M DAU learners x 5 searches = 5\*10^6 / 10^5 s = 50 rps avg; x10-20 peak = \~1k rps (read heavy)
- Lesson bookings: \~100k lessons/day -> \~1 rps avg, \~20 rps peak
- Slots: 150k tutors x 8 weeks x 7 days x 48 slots (30m) = \~400M rows x 100B = \~40GB
- Lessons: 100k/day x 365 x 5y = \~180M rows x 300B = \~55GB
- Payments: \~180M rows / 5y x 300B = \~55GB
- Tutors: 150k rows x 1K = \~150MB
- Postgres total: \~130GB in 5y, \~200GB with bloat headroom -> single primary + replicas, no sharding (limit is 1-2TB)
- ES: 150k tutor docs x 2KB = 300MB (with availability windows up to 1GB) -> fits in RAM, replicas x3
- Redis (ML features): 150k x 1KB = 150MB
- Events: \~1 booking/s + schedule edits -> tens of events/s at peak
- Classroom: 100k lessons/day x 50 min x 2 = \~10M participant-min/day

## Core entities

- Learner
- Tutor
- Slot - tutor availability
- Lesson
- Payment

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `GET` | `/api/v1/lessons?status&from&to&cursor` | My lessons (upcoming / history) | Auth: `JWT`<br>Returns: Lesson\[\] |
| `GET` | `/api/v1/lessons/{id}` | Lesson details | Auth: `JWT`<br>Returns: Lesson (+ tutor, slot, payment status) |
| `PUT` | `/api/v1/tutors/{id}/availability` | Tutor manages availability | Auth: `JWT`<br>Body: `{ weeklyRules[], exceptions[], timezone }` |
| `GET` | `/api/v1/tutors?lang&price_min&price_max&country&avail_from&avail_to&timezone&cursor` | Search tutors (ranked) | Auth: `JWT`<br>Returns: Tutor\[\] |
| `GET` | `/api/v1/tutors/{id}/slots?from&to&timezone` | Tutor availability (calendar view) | Auth: `JWT`<br>Returns: Slot\[\] |
| `POST` | `/api/v1/lessons` | Book a lesson | Auth: `JWT + Idempotency-Key`<br>Body: `{ tutorId, slotStart[] (UTC), durationMin, type: trial \| regular }`<br>Returns: Lesson { status: held -> booked after payment } |
| `DELETE` | `/api/v1/lessons/{id}` | Cancel a lesson | Auth: `JWT`<br>Returns: cancelled |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **Tutor table** | id (pk) · languages\[\] · price · country · timezone · rating · lessons\_count · static\_score · availability\_rules (JSONB: weekly + exceptions, tz) · availability\_exception: tutor\_id, date, (optional from/to) | PostgreSQL |
| **Slot table** | (tutor\_id, start\_at) (pk) UNIQUE · tutor\_id (fk) · start\_at (UTC) · status: available \| held \| booked · lesson\_id · hold\_expires\_at | PostgreSQL |
| **Lesson table** | id (pk) · idempotency\_key (unique) · payment\_id (fk) · tutor\_id (fk) · learner\_id (fk) · start\_at (UTC) · duration\_min · status: held \| booked \| completed \| cancelled · price · currency · created\_at · updated\_at | PostgreSQL |
| **Payment table** | id (pk) · provider: stripe \| ... · amount · currency · type: charge \| refund · status: pending \| succeeded \| failed · created\_at · updated\_at | PostgreSQL |
| **Outbox table** | id · type · payload · created\_at | PostgreSQL |
| **Indexes** | lesson (learner\_id, start\_at) · partial index on status='held' for the reaper | PostgreSQL |
| **ES tutor document** | languages\[\], price, country · rating, lessons\_done, response\_time · availability windows (next 14 days) · static\_score (fallback) · eventually consistent (seconds) | Search index (Elasticsearch) |
| **Search result cache entry** | key: search:v1:{sha256(normalized filters + tz\_bucket)} · value: up to 200 candidates \[(tutorId, static\_score), ...\] in ES order · TTL: 60s +/- 10s (jitter) | Redis cache (search results) |
| **ML features** | tutor:{id}:features {base\_score, conv\_trial\_to\_regular, retention\_90d, resp\_time\_h, seg\_scores{...}} TTL 48h · learner:{id}:features {level, goal, budget, langs, trials\_taken} TTL 48h | Redis (ML scores, features), noeviction |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **Learner (web / mobile)** | Searches tutors and books lessons over REST |  |
| **Tutor (web / mobile)** | Manages availability over REST |  |
| **CDN** | Tutor photos, intro videos, statics (not for API) |  |
| **API Gateway** | Auth (token bucket in Redis), rate limiting, LB / routing |  |
| **Search service** | Stateless; search tutors (filters, tz): ES candidates top-200, then ML ranking; caches results |  |
| **Redis cache (search results)** | Search result cache: hash(filters + tz bucket), TTL 60s, LRU, first pages only, jittered TTL | Redis |
| **Search index** | Tutor documents with availability windows | Elasticsearch |
| **Ranking service (ML)** | score(learner, candidates): ML algorithm recommends the best tutors |  |
| **Redis (ML scores, features)** | Precomputed ML scores and features; noeviction | Redis |
| **Tutor service** | Stateless; set availability, get slots; writes rules used to materialize slots |  |
| **Lesson service** | Stateless; view lessons, booking, cancel; runs the booking, confirm, cancel and refund transactions |  |
| **PostgreSQL** | Tutors, slots, lessons, payments, outbox; read replicas | PostgreSQL |
| **Slot materializer** | CronJob in k8s (daily, +1 day to horizon): expands rules into 30-min slots for today+56d | Kubernetes CronJob |
| **Reaper** | CronJob in k8s (every 1 min): returns expired holds to available | Kubernetes CronJob |
| **Third-party payment provider (Stripe)** | Payment intents and signed webhook callbacks | Stripe |
| **Events queue** | Event queue partitioned by tutorId; fed by outbox relay vs Debezium | Kafka |
| **Indexer (ES upsert)** | Kafka consumer; on tutor/slot event reads current state from Postgres, builds the tutor doc (profile + free windows 14d), upserts to ES idempotently with debounce per tutor |  |
| **Notification & calendar sync** | Consumes lesson events |  |
| **Classroom service** | Rooms, join tokens, presence; WS signaling, chat, whiteboard, materials |  |
| **RTC provider (Agora)** | SFU + TURN global network; media bypasses the backend | Agora |
| **Recording** | Optional cloud recording with consent | S3 |
| **Learner & Tutor (browser / app)** | Joins the live lesson |  |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **Learner (web / mobile)** ↔ **API Gateway**: Restful
- **Tutor (web / mobile)** ↔ **API Gateway**: Restful
- **Learner (web / mobile)** → **CDN**
- **API Gateway** ↔ **Search service**: search tutors(filters, tz)
- **API Gateway** ↔ **Tutor service**: set availability, get slots
- **API Gateway** ↔ **Lesson service**: view lessons, booking, cancel
- **Search service** ↔ **Redis cache (search results)**: get / put results
- **Search service** ↔ **Search index**: 1\) Elasticsearch candidates top-200
- **Search service** ↔ **Ranking service (ML)**: 2\) rank(top-200)
- **Ranking service (ML)** ↔ **Redis (ML scores, features)**
- **Tutor service** ↔ **PostgreSQL**: write rules to materialize slots
- **Lesson service** ↔ **PostgreSQL**: view lessons (history); tx: reserve slots + create lesson + create payment (pending); tx: confirm (webhook) / cancel / refund
- **Lesson service** → **Third-party payment provider (Stripe)**: create payment intent (amount, lessonId)
- **Third-party payment provider (Stripe)** → **Lesson service**: signed webhook callback: paid / failed -> held -> booked \| available
- **Slot materializer** → **PostgreSQL**
- **Reaper** → **PostgreSQL**
- **PostgreSQL** → **Events queue**: outbox relay vs Debezium
- **Events queue** → **Indexer (ES upsert)**: tutor / slot changed
- **Indexer (ES upsert)** ↔ **PostgreSQL**
- **Indexer (ES upsert)** → **Search index**: upsert tutor doc + availability windows
- **Events queue** → **Notification & calendar sync**: lessons events
- **Events queue** → **Classroom service**: lesson.booked -> create room; lesson.started / ended &lt;- presence
- **Learner & Tutor (browser / app)** ↔ **Classroom service**: join: WS signaling, chat, whiteboard, materials
- **Classroom service** ↔ **RTC provider (Agora)**: room, tokens (REST); webhooks: joined/left
- **Learner & Tutor (browser / app)** ↔ **RTC provider (Agora)**: media: WebRTC (SRTP/UDP) audio/video/screen share
- **RTC provider (Agora)** → **Recording**: cloud recording

## Deep dives & trade-offs

### Preventing double booking

**Decision:** DB-level conditional UPDATE + UNIQUE(tutor\_id, start\_at): 0 rows updated = 409 Conflict; hold with TTL + reaper; idempotency key.

**Why:** Written comparison: check-then-insert in app code races between read and write; a distributed lock (Redis SETNX + TTL) adds an extra hop and the lock is lost on failover - fine for ticket surges, overkill here; the DB-level approach is atomic, needs no lock service, and one row per slot means no hot partition.

### Lesson booking saga

**Decision:** 1\) POST /lessons + Idempotency-Key sets slots to held (hold\_expires\_at = now()+10m) only where status=available, else 409; 2) create a payment intent at the provider (client pays); 3) signed, idempotent webhook moves held -> booked with an outbox event in the same tx; 4) expired hold -> reaper -> available again; 5) cancel -> booked -> cancelled -> refund (compensating step).

**Why:** Written flow; payments are asynchronous via webhook (robust, the provider is the source of truth) rather than a synchronous charge in the request (simple, but blocks on the provider).

### Booking several slots at once

**Decision:** One transaction holds all requested slots (WHERE tutor\_id = :t AND start\_at = ANY(:slots) AND status = available); if the row count does not match, ROLLBACK and return 409 with the slots already taken; insert one lesson per slot and one payment for the total; one payment intent for the total; the webhook books all lessons and slots.

**Why:** Written as SQL on the diagram (comments in Ukrainian, translated).

### Webhook confirmation transaction

**Decision:** One transaction: UPDATE payment to succeeded only WHERE status='pending' (0 rows = already processed, exit); set all lessons of the payment from held to booked; set their slots from held to booked and clear hold\_expires\_at; insert an outbox event per lesson; COMMIT.

**Why:** Written as SQL; makes webhook handling replay safe (security note: webhook signature + idempotency).

### Holds and the reaper

**Decision:** Holds live in Postgres; a reaper CronJob every minute runs UPDATE slot SET status='available' WHERE status='held' AND hold\_expires\_at &lt; now(), helped by a partial index on status='held'.

**Why:** Written trade-off: hold in Postgres + reaper is durable with no phantom holds, vs Redis TTL which is faster but lost on failover.

### Materialized slots

**Decision:** Tutor availability rules (weekly schedule + exceptions + tz, JSONB) are expanded into concrete 30-min UTC slot rows for 8 weeks ahead (today+56d) by a daily CronJob using INSERT ... ON CONFLICT (tutor\_id, start\_at) DO NOTHING; a rule change regenerates only free slots, booked slots are never touched.

**Why:** Written trade-off: materialized slots give an O(1) check and a simple UNIQUE constraint, vs rules-only (less storage, but compute on read and hard to lock).

### Search and ranking

**Decision:** Filters -> ES candidates (top-200); ML score from an offline nightly batch stored in Redis plus online features (goals, budget, tz overlap); business rules (new-tutor boost, diversity); fallback to static\_score if ranking is down.

**Why:** Written trade-offs: Postgres + ES (ranking, facets, offloads reads) vs Postgres full-text (one store, simpler); precomputed ML scores in Redis (cheap, fast) vs online scoring (fresh, but more latency and cost).

### Search result cache

**Decision:** Cache key hash(filters + tz bucket), up to 200 candidates in ES order, TTL 60s with +/-10s jitter, LRU, first pages only.

**Why:** Written trade-off: fewer ES hits vs freshness (a slot may look free for a minute); jittered TTL against cache stampede.

### Consistency per path

**Decision:** Eventual consistency (AP) for search; strong consistency (CP) for lesson booking; booking always reads the primary while calendars and history use read replicas.

**Why:** Written in the NFRs and trade-offs: read replicas scale reads but have replication lag.

### No sharding

**Decision:** Single PostgreSQL primary + read replicas, no sharding.

**Why:** Written estimate: \~130GB in 5 years (\~200GB with bloat) against a 1-2TB limit. If sharding were needed, the written trade-off prefers tutor\_id (a lesson tx stays single-shard) over learner\_id (fast "my lessons", but booking crosses shards).

### Event integration and indexing

**Decision:** Outbox + relay (vs Debezium) publishes to an events queue partitioned by tutorId; the indexer reads current state from Postgres, builds the tutor doc and upserts it to ES idempotently with per-tutor debounce.

**Why:** Written trade-off: Kafka events (decoupled consumers, replay) vs direct sync calls (simple, but tight coupling and cascading failures).

### Idempotent booking requests

**Decision:** Idempotency-Key header on POST /lessons, stored as a unique column on the lesson.

**Why:** Written trade-off: safe retries vs client-side dedupe (unreliable).

### Security

**Decision:** Per-resource authz (learner sees own lessons, tutor own calendar); PII minimized and cards never stored (PCI via provider); rate limit search & booking per user / IP and anti-scraping; webhook signature + idempotency; signed URLs for media.

**Why:** Written security notes; meets the security NFR.

### Live classroom (follow-up)

**Decision:** Buy a global RTC network (Agora SFU + TURN) instead of a self-hosted SFU; room per booking created on lesson.booked; per-role join tokens issued at T-5m with TTL 2h; presence webhooks drive lesson.started; auto-confirm 15 min after end if no dispute; no-show after 15 min -> cancel + refund policy; audio-only fallback, reconnect with the same token, region-aware edge; optional recording to S3 with consent.

**Why:** Written: real-time conferencing (&lt; 300 ms) needs WebRTC over UDP, not streaming via CDN/HLS; at \~10M participant-min/day quality is the product, so buy and self-host an SFU only when \$/min hurts (RTC provider: global quality, \$/min vs self-hosted SFU: control, ops).

## Related fundamentals

- [Common trade-offs](../playbook/tradeoffs.md) · Interview playbook
- [Dealing with contention](../patterns/contention.md) · Patterns
- [Multi-step processes (the Saga pattern)](../patterns/multi-step-processes.md) · Patterns
- [Locking](../fundamentals/locking.md) · Fundamentals
- [SQL databases](../fundamentals/databases/sql.md) · Fundamentals
- [Elasticsearch](../fundamentals/databases/elasticsearch.md) · Fundamentals
- [Caching](../fundamentals/caching.md) · Fundamentals
- [Queues and Kafka](../fundamentals/queues-and-kafka.md) · Fundamentals
- [Scaling reads](../patterns/scaling-reads.md) · Patterns
- [Real-time updates](../patterns/real-time-updates.md) · Patterns
- [Security](../fundamentals/security.md) · Fundamentals
- [CDN](../fundamentals/cdn.md) · Fundamentals

## Related notes

- [Calendar data model](../case-studies/calendar-data-model.md) · Case study
- [Amazon Kindle payments](../case-studies/kindle-payments.md) · Case study
- [Notification system #1](../case-studies/notification-system-1.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

← [Ticketmaster](ticketmaster.md) · [Solutions](README.md) · [Uber](uber.md) →

<!-- END GENERATED: nav -->
