<!--
title: Design Tinder
short: Tinder
category: social
board: tinder
patterns: atomic match check in Redis; write-optimized store (Cassandra LSM); search index (inverted index)
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › Tinder

<!-- END GENERATED: breadcrumb -->

# Design Tinder

A swipe-based dating app that writes swipes to Cassandra for high write throughput, detects matches atomically in a Redis swipe cache, serves profile stacks precomputed nightly in Redis plus Elasticsearch fed by CDC, and notifies matches through APN or FCM.

**Patterns:** API gateway · load balancer · rate limiting · authentication & authorization (JWT/OAuth) · saga · change data capture (CDC) · search index (inverted index) · scheduler / delayed jobs · precomputed results cache (nightly) · atomic match check in Redis · push notifications (APNs/FCM) · write-optimized store (Cassandra LSM)

[![Tinder architecture diagram](../excalidraw/images/tinder.png)](../excalidraw/images/tinder.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Ftinder.excalidraw) · [Download .excalidraw](../excalidraw/tinder.excalidraw)

## Functional requirements

- User can set their preferences (age, gender, etc).
- User can view a stack of potential profiles that match preferences and are close to current location.
- User can swipe left (no) / right (yes).
- 2 users swipe right, match -> notification.

## Out of scope

- Creating a profile.

## Non-functional requirements

- Availability >> consistency.
- Consistency for swipes.
- Low latency stack loading (\~300ms): pre compute profiles in advance.
- 10M DAU.
- Scale to handle high write throughput for swipes.

## Estimates

- 10M \* 100 = 1B swipes per day
- 1B / 100K (seconds in day) = 10k swipes per second
- 10k swipes \* 10 (surge) = 100k (peak) swipes per second

## Core entities

- Profile
- Swipe
- Match
- Stack

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `POST` | `/api/v1/profiles?age={}&gender={}&radius={}` | User can set their preferences. | Auth: `JWT \| userToken \| sessionToken`<br>Returns: 201 |
| `GET` | `/api/v1/stack?lat={}&long={}` | User can view a stack of potential profiles. | Auth: `JWT \| userToken \| sessionToken`<br>Returns: Profile\[\] |
| `POST` | `/api/v1/swipe/{userId}` | User can swipe left (no) / right (yes). | Auth: `JWT \| userToken \| sessionToken`<br>Body: `{ decision: yes \| no }`<br>Returns: 200 Match |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **Swipe** | userId1 · userId2 · decision: yes \| no · createdAt | Swipe database (Cassandra) |
| **Profile** | id (pk) · name · email · minAgePreferences · maxAgePreferences · agePreferences · maxDistance · latestLocation | SQL Database |
| **Match** | userId1 · userId2 · createdAt | SQL Database |
| **Swipe cache entry** | key: user1:user2 · value: true | Redis (LRU) |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **User** | Client; receives match notifications via APN or FCM |  |
| **API Gateway** | Load balancing, rate limiting, auth |  |
| **Swipe service** | Records swipes, checks for inverse swipes and creates matches |  |
| **Swipe cache** | Swipe pairs for match detection; single threaded, atomic write | Redis |
| **Swipe database** | Stores swipes; best for writes | Cassandra |
| **Profile service** | Sets preferences, serves stacks of profiles and profile search |  |
| **SQL Database** | Profiles, preferences and matches | MySQL/Postgres |
| **ElasticSearch** | Profile search, fed from the SQL database by CDC | Elasticsearch |
| **Precomputed profiles stack** | Stacks of profiles computed in advance | Redis |
| **Cron job** | Every night runs heavy queries to precompute profile stacks |  |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **User** ↔ **API Gateway**
- **API Gateway** ↔ **Swipe service**: swipe (yes \| no)
- **API Gateway** ↔ **Profile service**: set preferences; get stack of profiles
- **Swipe service** ↔ **Swipe cache**: swipe
- **Swipe service** ↔ **Swipe database**: swipe
- **Swipe service** ↔ **SQL Database**: match
- **Swipe service** ↔ **User**: APN or FCM to notify if match
- **Profile service** ↔ **SQL Database**: preferences
- **Profile service** ↔ **ElasticSearch**: search profiles
- **Profile service** ↔ **Precomputed profiles stack**: get stack of profiles
- **Cron job** ↔ **SQL Database**
- **Cron job** ↔ **Precomputed profiles stack**
- **SQL Database** → **ElasticSearch**: CDC change data capture

## Deep dives & trade-offs

### Storing a high volume of swipes

**Decision:** Cassandra as the swipe database.

**Why:** Up to 100k swipes per second at peak. Cassandra writes to a log (disk), writes to a memtable (memory), acks the write to the user and periodically flushes memory to disk, while MySQL/Postgres write to a commit log, then do the DB write on disk, seeking to the right spot to change or add a row.

### Detecting a match

**Decision:** Put the swipe in the Redis cache as user1:user2 and check whether the inverse swipe user2:user1 exists; LRU cache; Redis is single threaded with atomic writes.

### Keeping Cassandra and Redis consistent

**Decision:** Use Saga for the distributed transaction across Cassandra and Redis.

**Why:** For consistency with Cassandra and Redis.

### Low latency stack loading

**Decision:** A cron job runs heavy queries every night and stores precomputed profile stacks in Redis; Elasticsearch serves profile search.

**Why:** Low latency stack loading (\~300ms) by pre computing profiles in advance; both stores are used to improve the speed of getting stack profiles and search profiles.

### Keeping search in sync

**Decision:** Change data capture from the SQL database to Elasticsearch.

### Match notification

**Decision:** Notify matched users through APN or FCM.

## Related fundamentals

- [Cassandra](../fundamentals/databases/cassandra.md) · Fundamentals
- [Elasticsearch](../fundamentals/databases/elasticsearch.md) · Fundamentals
- [SQL vs NoSQL](../fundamentals/databases/sql-vs-nosql.md) · Fundamentals
- [Caching](../fundamentals/caching.md) · Fundamentals
- [Multi-step processes (the Saga pattern)](../patterns/multi-step-processes.md) · Patterns
- [Scaling writes](../patterns/scaling-writes.md) · Patterns

## Related notes

- [Notification system #1](../case-studies/notification-system-1.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

← [Strava](strava.md) · [Solutions](README.md) · [YouTube](youtube.md) →

<!-- END GENERATED: nav -->
