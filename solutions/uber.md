<!--
title: Design Uber
short: Uber
category: marketplaces
board: uber
patterns: geospatial index (geohash / quadtree); distributed lock; message queue
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › Uber

<!-- END GENERATED: breadcrumb -->

# Design Uber

Gives riders a fare estimate and matches them with a driver in under a minute by queueing ride requests per region, finding nearby drivers in a Redis geohash cache updated every 5 s, and locking each driver in Redis so a ride and a driver match one-to-one.

**Patterns:** API gateway · load balancer · rate limiting · authentication & authorization (JWT/OAuth) · message queue · sharding / partitioning · geospatial index (geohash / quadtree) · distributed lock · push notifications (APN, Firebase)

[![Uber architecture diagram](../excalidraw/images/uber.png)](../excalidraw/images/uber.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Fuber.excalidraw) · [Download .excalidraw](../excalidraw/uber.excalidraw)

> [!NOTE]
> This board includes pasted third-party illustrations or screenshots; they are not covered by this repository's license.

## Functional requirements

- Users should be able to input start and destination and get an estimated fare
- Users should be able to request a ride based on the estimate
- Drivers should be able to accept or deny a request and navigate to pickup

## Out of scope

- Multiple car types
- Rating for drivers
- Scheduling the ride in advance

## Non-functional requirements

- Low latency matching: &lt; 1 min to match or failure
- Consistency of matching (ride to driver is 1:1)
- Highly available outside the matching
- Handle high throughput, surges for peak hours or special events: 100s of thousands of requests

## Estimates

- 6M drivers
- 3M active of them
- 3M / 5 = 600 transactions per second (as written)

## Core entities

- Driver
- Rider
- Ride
- Location

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `POST` | `/api/v1/ride/fare-estimate` | Input start and destination and get an estimated fare | Auth: `JWT`<br>Body: `{ source, destination }`<br>Returns: Ride |
| `PUT` | `/api/v1/ride/request` | Request a ride based on the estimate | Auth: `JWT`<br>Body: `{ rideId }`<br>Returns: 200 |
| `PUT` | `/api/v1/ride/driver/accept` | Driver accepts or denies a request | Body: `{ rideId, true/false }` |
| `POST` | `/api/v1/driver/location/update` | Driver location update | Body: `{ lat, long }` |
| `PUT` | `/api/v1/ride/driver/update` | Driver update on pickup/dropoff | Body: `{ rideId, status: pickedup \| droppedoff }`<br>Returns: lat/long |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **Ride table** | id (pk) · riderId · driverId ? · fare · eta · source · destination · status: fare-estimated \| matched | Primary DB (MySQL/NoSQL) |
| **Driver table** | id (pk) · metadata · status: in\_ride \| offline \| available \| request\_sent | Primary DB (MySQL/NoSQL) |
| **Rider table** | id (pk) · metadata | Primary DB (MySQL/NoSQL) |
| **Driver location** |  | Location cache (Redis geohashing, geospatial index) |
| **Driver lock** | SET driverId True EXPIRE 5s | Distributed lock (Redis) |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **Rider** | Mobile app | iOS/Android |
| **Driver** | Mobile app | iOS/Android |
| **API gateway** | Load balancing, rate limiting, auth |  |
| **Ride service** | Fare estimates and ride acceptance; gets current ETA from 3rd party mapping |  |
| **3rd party mapping** | Provides the current ETA |  |
| **Primary DB** | Rides, drivers, riders | MySQL/NoSQL |
| **Queue** | Ride requests, partitioned by region |  |
| **Ride matching service** | Matches riders and drivers |  |
| **Distributed lock** | Atomic ride booking; one pending request per driver | Redis |
| **Location service** | Updates driver locations |  |
| **Location cache** | Stores driver locations in a geospatial index | Redis (geohashing) |
| **Notification service** | Push notifications to rider and driver phones | APN, Firebase |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **Rider** ↔ **API gateway**
- **Driver** ↔ **API gateway**
- **API gateway** ↔ **Ride service**: get fare estimate; accept
- **Ride service** ↔ **3rd party mapping**: get current ETA
- **Ride service** ↔ **Primary DB**
- **API gateway** → **Queue**: request ride
- **Queue** → **Ride matching service**
- **Ride matching service** ↔ **Location cache**: get driver locations
- **Ride matching service** ↔ **Distributed lock**: atomic ride booking
- **Ride matching service** → **Notification service**: send notification to phone
- **Notification service** → **Rider**
- **Notification service** → **Driver**
- **API gateway** ↔ **Location service**: update location every 5 sec
- **Location service** → **Location cache**: update location

## Deep dives & trade-offs

### Consistency of matching

**Decision:** Never send more than one request at a time for a given ride, and never send any driver more than one request at a time; lock the driver in Redis with SET driverId True EXPIRE 5s (atomic ride booking)

**Why:** Matches the 'ride to driver is 1:1' requirement.

### Matching loop

**Decision:** Pseudocode in an embedded image: while (noMatch) { driver = nextDriver; lock(driver); sendNotification(driver); wait(10s) }

### Driver locations

**Decision:** Drivers send location every 5 sec to the Location service, which writes to a Redis geohash location cache (geospatial index) that the matching service queries

### Request intake

**Decision:** Ride requests go through a queue partitioned by region to the Ride matching service

### ETA and fare

**Decision:** Ride service gets the current ETA from a 3rd party mapping service

## Related fundamentals

- [Interview framework](../playbook/framework.md) · Interview playbook
- [Locking](../fundamentals/locking.md) · Fundamentals
- [Dealing with contention](../patterns/contention.md) · Patterns
- [Real-time updates](../patterns/real-time-updates.md) · Patterns
- [Caching](../fundamentals/caching.md) · Fundamentals
- [Queues and Kafka](../fundamentals/queues-and-kafka.md) · Fundamentals
- [Scaling writes](../patterns/scaling-writes.md) · Patterns

<!-- BEGIN GENERATED: nav -->

---

← [Tutoring Marketplace](tutoring-marketplace.md) · [Solutions](README.md)

<!-- END GENERATED: nav -->
