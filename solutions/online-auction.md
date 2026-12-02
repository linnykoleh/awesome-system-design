<!--
title: Design an Online Auction
short: Online Auction
category: marketplaces
board: online-auction
patterns: event streaming (Kafka); pessimistic locking; server-sent events (SSE)
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › Online Auction

<!-- END GENERATED: breadcrumb -->

# Design an Online Auction

Bids go through a producer into Kafka partitioned by auctionId for durability and per-auction ordering; the Bid Service consumes them and keeps strong consistency by locking one auction row and comparing against a stored maxBidPrice, then pushes new max bids to viewers over SSE, with Redis Pub/Sub broadcasting bids across Bid Service instances to support 10M concurrent auctions.

**Patterns:** API gateway · load balancer · rate limiting · authentication & authorization (JWT/OAuth) · sharding / partitioning · event streaming (Kafka) · message queue · pessimistic locking · denormalization · server-sent events (SSE) · pub/sub

[![Online Auction architecture diagram](../excalidraw/images/online-auction.png)](../excalidraw/images/online-auction.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Fonline-auction.excalidraw) · [Download .excalidraw](../excalidraw/online-auction.excalidraw)

## Functional requirements

- Users should be able to create an auction
- Users should be able to make a bid
- Users should be able to view auction details and bid history

## Non-functional requirements

- Strong consistency for bids
- Fault tolerance on bid placing (can't drop any bids)
- Real-time client updates on bid history
- Handle 10M concurrent auctions
- Handle 100M DAU

## Estimates

- 10M concurrent auctions
- 100M DAU
- Storage: 10M \* 1Kb = 10^7 \* 10^3 = 10Tb

## Core entities

- User
- Auction
- Item
- Bid

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `POST` | `/api/v1/auctions` | Create an auction | Auth: `JWT (header)`<br>Body: `{ Item, startPrice, endPrice, startingPrice }`<br>Returns: Auction |
| `POST` | `/api/v1/auctions/{auctionId}` | Make a bid | Auth: `JWT (header)`<br>Body: `{ Bid }`<br>Returns: Bid |
| `GET` | `/api/v1/auctions/{auctionId}` | View auction details | Auth: `JWT (header)`<br>Returns: Auction & Item |
| `GET` | `/api/v1/auctions/{auctionId}/bids?page={}&size={}` | View bid history | Auth: `JWT (header)`<br>Returns: Bid\[\] |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **Auction table** | id (pk) · itemId · startTime · endTime · userId · startingPrice · maxBidPrice | Database (sharding by auctionId) |
| **Item table** | id (pk) · name · description · imageUrl | Database (sharding by auctionId) |
| **Bid table** | id (pk) · itemId · price · userId · createdAt · status: accepted \| rejected | Database (sharding by auctionId) |
| **SSE connections map** | auctionId -> \[sseConnection, ...\] (e.g. auction1: \[sseCon1, sseCon2\]) | Bid Service instance memory |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **User** | Creates auctions, bids, receives max-bid updates over SSE |  |
| **API Gateway** | Load balancing, rate limiting, auth |  |
| **Auction Service** | Creates and returns auctions |  |
| **Bid Producer** | Accepts createBid() and writes bids to Kafka |  |
| **Kafka** | Durable bid queue, partitioned by auctionId | Kafka |
| **Bid Service** | Polls bids from Kafka, saves them, serves bid history, pushes max-bid updates over SSE, exchanges new bids via Pub-Sub |  |
| **Database** | Stores auctions, items and bids; sharded by auctionId |  |
| **Pub-Sub** | Broadcasts new bids between Bid Service instances | Redis |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **User** ↔ **API Gateway**
- **API Gateway** ↔ **Auction Service**: createAuction(); getAuction(auctionId)
- **Auction Service** ↔ **Database**: createAuction; getAuction
- **API Gateway** → **Bid Producer**: createBid()
- **Bid Producer** → **Kafka**
- **Bid Service** → **Kafka**: poll
- **Bid Service** ↔ **Database**: saveBid
- **API Gateway** ↔ **Bid Service**: getBids(auctionId)
- **Bid Service** → **User**: SSE for max bid updated
- **Bid Service** → **Pub-Sub**: new bid comes in
- **Pub-Sub** → **Bid Service**: listening for auctions

## Deep dives & trade-offs

### Strong consistency for bids

**Decision:** Store the max bid in the database (maxBidPrice on the Auction table): lock the single auction row, read the max bid, write the bid as accepted or rejected, update maxBidPrice if the new bid is higher, commit. Caching the max bid in Redis is also marked acceptable.

**Why:** Rejected: row-level locking (SELECT ... FOR UPDATE), SERIALIZABLE isolation for the whole DB, and a distributed lock (noted as needed when locks are longer than a DB transaction; high write throughput).

### Fault tolerance and durability

**Decision:** Use a message queue (Kafka, partitioned by auctionId) in front of the Bid Service.

**Why:** Durable storage, buffering against load spikes, and ordering within an auction (partitioning by auctionId).

### Real-time highest bid

**Decision:** Push the current max bid with SSE.

**Why:** WebSocket is marked overkill here; long polling for the max bid is acceptable but SSE is preferred.

### Scaling to 10M concurrent auctions

**Decision:** Pub-sub broadcasting via Redis between Bid Service instances; each instance keeps a map of auctionId to its SSE connections.

**Why:** When an instance receives a new bid it publishes it; other instances subscribed to the channel forward it to their client connections watching that auction. A dispatcher service (ZooKeeper/etcd) is rejected.

## Related fundamentals

- [Dealing with contention](../patterns/contention.md) · Patterns
- [Real-time updates](../patterns/real-time-updates.md) · Patterns
- [Scaling writes](../patterns/scaling-writes.md) · Patterns
- [Locking](../fundamentals/locking.md) · Fundamentals
- [Queues and Kafka](../fundamentals/queues-and-kafka.md) · Fundamentals

<!-- BEGIN GENERATED: nav -->

---

← [McDonald's Order Tracking](mcdonalds.md) · [Solutions](README.md) · [Ticketmaster](ticketmaster.md) →

<!-- END GENERATED: nav -->
