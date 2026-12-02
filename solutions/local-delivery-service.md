<!--
title: Design a Local Delivery Service
short: Local Delivery Service
category: marketplaces
board: local-delivery-service
patterns: sharding / partitioning; read replicas; third-party travel-time API
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › Local Delivery Service

<!-- END GENERATED: breadcrumb -->

# Design a Local Delivery Service

Lets users find items deliverable within one hour by resolving nearby distribution centers (cached, with travel time from a third-party service) and checking their inventory, and places orders with atomic transactions on the leader of a region-partitioned ACID database so two users cannot order the same item.

**Patterns:** API gateway · load balancer · rate limiting · authentication & authorization (JWT/OAuth) · read replicas · sharding / partitioning · in-service cache of distribution centers · third-party travel-time API

[![Local Delivery Service architecture diagram](../excalidraw/images/local-delivery-service.png)](../excalidraw/images/local-delivery-service.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Flocal-delivery-service.excalidraw) · [Download .excalidraw](../excalidraw/local-delivery-service.excalidraw)

## Functional requirements

- User should be able to find items by location (deliverable within 1h)
- User should be able to order multiple items

## Non-functional requirements

- Search should be fast
- Strong consistency: two users cannot order the same item

## Estimates

- 100K items in catalog

## Core entities

- Inventory - physical instance of an item, located at a DC
- Item - type of item (e.g. chips); what customers actually care about; used to determine which items are available to a user; inventory is stored in DCs
- DistributionCenter - physical location where items are stored
- Order - collection of Inventory ordered by a user

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `GET` | `/api/v1/find?long={}&lat={}&keywords={}&page_size={}&page_num={}` | Find items | Returns: { items: { itemId, name, quality }\[\] } |
| `POST` | `/api/v1/order` | Place the order | Body: `{ long, lat, items }`<br>Returns: Order \| Failure |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **DistributionCenter table** | id (pk) · lat · long | DistributionCenter Database (partitioned by region) |
| **Item table** | id (pk) · name · description | Inventory, Items, Orders Database (ACID, read replica, partitioned by region) |
| **Inventory table** | id (pk) · itemId (fk) · dcId · quantity | Inventory, Items, Orders Database (ACID, read replica, partitioned by region) |
| **Order table** | inventoryId · userId · price · location · ... | Inventory, Items, Orders Database (ACID, read replica, partitioned by region) |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **User** | Searches items and places orders |  |
| **API Gateway** | Load balancing, rate limiting, auth |  |
| **Availability service** | Handles findItems(): finds nearby DCs, then the items available in them |  |
| **Nearby service** | Finds DCs within 1 hour of a location; keeps cached DCs |  |
| **Travel time service** | Third-party service used to calculate distance | third party |
| **DistributionCenter Database** | Stores distribution centers; partitioned by region |  |
| **Order service** | Handles placeOrder(); places the order on the database leader using atomic transactions |  |
| **Inventory, Items, Orders Database** | Stores inventory, items and orders; ACID, read replica, partitioned by region |  |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **User** ↔ **API Gateway**
- **API Gateway** ↔ **Availability service**: findItems()
- **API Gateway** ↔ **Order service**: placeOrder()
- **Availability service** ↔ **Nearby service**: find nearby DC by location
- **Nearby service** ↔ **DistributionCenter Database**: Find DCs in 1H distance
- **Nearby service** ↔ **Travel time service**: Use third-party service to calculate distance
- **Availability service** → **Inventory, Items, Orders Database**: DC \[\]
- **Inventory, Items, Orders Database** → **Availability service**: Items \[\]
- **Order service** ↔ **Inventory, Items, Orders Database**: place order to the leader using atomic transactions

## Deep dives & trade-offs

### Preventing two users from ordering the same item

**Decision:** Orders are placed on the database leader using atomic (ACID) transactions.

**Why:** Written NFR: strong consistency - two users cannot order the same item.

### Finding DCs within one hour

**Decision:** The Nearby service caches DCs, queries DCs within 1H distance, and uses a third-party travel time service to calculate distance.

### Read scaling and partitioning

**Decision:** The inventory/items/orders database has a read replica; both databases are partitioned by region.

## Related fundamentals

- [SQL databases](../fundamentals/databases/sql.md) · Fundamentals
- [Dealing with contention](../patterns/contention.md) · Patterns
- [Scaling reads](../patterns/scaling-reads.md) · Patterns
- [Locking](../fundamentals/locking.md) · Fundamentals
- [Caching](../fundamentals/caching.md) · Fundamentals

<!-- BEGIN GENERATED: nav -->

---

← [Miro](miro.md) · [Solutions](README.md) · [McDonald's Order Tracking](mcdonalds.md) →

<!-- END GENERATED: nav -->
