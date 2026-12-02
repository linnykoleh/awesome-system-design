<!--
title: Design Strava
short: Strava
category: social
board: strava
patterns: top-K / heap; client-side offline buffering and sync; client polling
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › Strava

<!-- END GENERATED: breadcrumb -->

# Design Strava

An activity tracker that records GPS points on the device so it works offline, stores activities and routes behind one Activity Service, shares friends' activities by polling and ranks athletes with Redis sorted sets.

**Patterns:** API gateway · load balancer · rate limiting · authentication & authorization (JWT/OAuth) · top-K / heap · object storage · client-side offline buffering and sync · client polling · periodic aggregation job · hot/warm/cold storage tiering

[![Strava architecture diagram](../excalidraw/images/strava.png)](../excalidraw/images/strava.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Fstrava.excalidraw) · [Download .excalidraw](../excalidraw/strava.excalidraw)

## Functional requirements

- Users should be able to start, pause, stop, and save their runs and rides
- While running or cycling, users should be able to view activity data, including route, distance, and time
- Users should be able to view details about their own completed activities as well as the activities of their friends

## Out of scope

- Adding or deleting friends (friend management)
- Authentication and authorization
- Commenting or liking runs
- Compliance with data privacy regulations like GDPR
- Advanced security measures

## Non-functional requirements

- The system should be highly available (availability >> consistency)
- The app should function in remote areas without network connectivity
- The app should provide the athlete with accurate and up-to-date local statistics during the run/ride
- The system should scale to support 10 million concurrent activities

## Core entities

- User
- Activity
- Route
- Friend

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `POST` | `/api/v1/activities` | Start a run or ride | Auth: `JWT`<br>Body: `{ type: "RUN" \| "RIDE" }`<br>Returns: Activity |
| `PATCH` | `/api/v1/activities/{activityId}` | Pause, resume or save (complete) an activity | Auth: `JWT`<br>Body: `{ state: "STARTED" \| "PAUSED" \| "COMPLETE" }`<br>Returns: Activity |
| `POST` | `/api/v1/activities/{activityId}/routes` | Add a GPS point while running or cycling | Auth: `JWT`<br>Body: `{ location: GPSCoordinate }`<br>Returns: Activity |
| `GET` | `/api/v1/activities?mode={USER\|FRIENDS}&page={page}&pageSize={pageSize}` | List own or friends' activities | Auth: `JWT`<br>Returns: Partial&lt;Activity>\[\] |
| `GET` | `/activities/{activityId}` | View activity details | Auth: `JWT`<br>Returns: Activity |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **Activity table** | id (pk) · type: RUN, BIKE · startTime · status · statusUpdateEvents: JSON · routeId · distance | Database |
| **Route table** | id (pk) · activityId (fk) · longitude · latitude · timestamp | Database |
| **Friend table** | user1 (pk) · user2 · createdAt | Database |
| **Leaderboard** |  | Redis Sorted Set |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **User (client app)** | Records GPS points into an in-memory activity buffer and persistent storage on the device | GPS, in-memory activity buffer, persistent storage |
| **API Gateway** | Load balancing, rate limiting, auth |  |
| **Activity Service** | Creates and updates activities, appends route points, computes distance, serves activity lists and details |  |
| **Database** | Stores activities, routes and friends |  |
| **Recent activity cache** | Caches recent activities |  |
| **Leaderboard** | Top athletes leaderboard | Redis Sorted Set |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **User** ↔ **API Gateway**
- **API Gateway** ↔ **Activity Service**
- **Activity Service** ↔ **Database**
- **Activity Service** ↔ **Recent activity cache**
- **Activity Service** ↔ **Redis Sorted Set for leaderboard**

## Deep dives & trade-offs

### Recording the route

**Decision:** The client records GPS coordinates at a constant interval (about 2 s for a ride, 5 s for a run) and sends them to the activity; the Activity Service updates the Route table and the distance field using the Haversine formula.

**Why:** Written as the flow for viewing route, distance and time during an activity.

### Tracking while offline

**Decision:** Record activity data locally on the device and sync it to the server once the run completes.

**Why:** The app should function in remote areas without network connectivity.

### Sharing activities with friends in real time

**Decision:** Use polling; WebSocket/SSE and pub/sub broadcast were rejected as over-engineering.

**Why:** Updates are predictable and real-time precision is not critical.

### Leaderboard of top athletes

**Decision:** Keep a real-time leaderboard in Redis Sorted Sets; periodic aggregation by a background job is also acceptable; querying the DB for all activities and summing by user was rejected.

### Data tiering

**Decision:** Hot data (recent activities) stays in fast, expensive storage; warm data (3-12 months old) moves to slower, cheaper storage; cold data (>1 year old) moves to archival storage like S3.

**Why:** Cost: older data moves to cheaper storage.

## Related fundamentals

- [Caching](../fundamentals/caching.md) · Fundamentals
- [Real-time updates](../patterns/real-time-updates.md) · Patterns
- [Scaling writes](../patterns/scaling-writes.md) · Patterns
- [Storage physics](../fundamentals/storage-physics.md) · Fundamentals
- [Interview framework](../playbook/framework.md) · Interview playbook

## Related notes

- [Top K problem](../case-studies/top-k.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

← [News Feed](news-feed.md) · [Solutions](README.md) · [Tinder](tinder.md) →

<!-- END GENERATED: nav -->
