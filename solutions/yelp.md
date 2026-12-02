<!--
title: Design Yelp
short: Yelp
category: analytics
board: yelp
patterns: search index (inverted index); geospatial index (geohash / quadtree); read replicas
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › Yelp

<!-- END GENERATED: breadcrumb -->

# Design Yelp

A business search and review service where Postgres is the source of truth with read replicas, Elasticsearch fed by CDC handles location, text and category search, average ratings are updated as each review arrives, and a unique constraint enforces one review per user per business.

**Patterns:** API gateway · load balancer · rate limiting · authentication & authorization (JWT/OAuth) · read replicas · change data capture (CDC) · search index (inverted index) · geospatial index (geohash / quadtree) · denormalization · unique database constraint

[![Yelp architecture diagram](../excalidraw/images/yelp.png)](../excalidraw/images/yelp.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Fyelp.excalidraw) · [Download .excalidraw](../excalidraw/yelp.excalidraw)

## Functional requirements

- User should be able to search for businesses (location, name, category).
- View business and their reviews.
- Leave the reviews (1-5 star + optional text).

## Non-functional requirements

- Availability >> consistency.
- Low latency on search (\~500ms).
- System should be able to scale to handle 10M businesses.
- System should be able to scale to handle 10M DAU.
- Constraint: 1 review per user, per business.

## Estimates

- 10M businesses
- 10M DAU
- 100M \* 100 bytes = 1TB

## Core entities

- Business
- User
- Review

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `GET` | `/api/v1/businesses?query={}&location={}&category={}&page={}&size={}` | Search for businesses (location, name, category). | Returns: Business\[\] |
| `GET` | `/api/v1/businesses/{businessId}` | View business. | Returns: Business 200 \| 404 |
| `GET` | `/api/v1/businesses/{businessId}/reviews?page={}&size={}` | View business reviews. | Returns: Review\[\] |
| `POST` | `/api/v1/reviews/{businessId}` | Leave a review (1-5 star + optional text). | Auth: `JWT`<br>Body: `{ rating, text? }`<br>Returns: Review 200 |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **Business** | id (pk) · name · description · location (lat/long) · address · category · avgRating · numReviews | Postgres |
| **Review** | id (pk) · userId · businessId · rating · text | Postgres (UNIQUE (user\_id, business\_id)) |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **User** | Client |  |
| **API Gateway** | Auth, rate limiting, load balancing |  |
| **Business service** | Search and view businesses |  |
| **Review service** | Adds reviews and recalculates the average rating |  |
| **Database Master** | Primary database | Postgres |
| **Database Slave** | Replica of the master | Postgres |
| **Elasticsearch** | Search: geospatial index for lat/long, inverted index for full text search, b-tree index for category search | Elasticsearch |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **User** ↔ **API Gateway**
- **API Gateway** ↔ **Business service**: search, view
- **API Gateway** ↔ **Review service**: addReview
- **Business service** ↔ **Elasticsearch**
- **Business service** ↔ **Database Master**
- **Review service** ↔ **Database Master**: recalculate avgRating
- **Database Master** → **Elasticsearch**: CDC
- **Database Master** → **Database Slave**

## Deep dives & trade-offs

### How would you efficiently calculate and update the average rating for businesses?

**Decision:** Update the average rating as new reviews are received: add the new review to the Review table and update the average rating in the Business table (best option). A message queue with a consumer and a periodic cron job are acceptable; calculating the average on the fly is rejected.

**Why:** Calculating on the fly needs AVG(r.rating) with a JOIN of reviews on business\_id; the message queue option adds complexity.

### How would you ensure a user can only leave one review per business?

**Decision:** Database constraint: ADD CONSTRAINT unique\_user\_business UNIQUE (user\_id, business\_id); application-level check rejected.

**Why:** An application-level check has a potential race condition.

### Search by location, name and category

**Decision:** Elasticsearch synced from the Postgres master by CDC, using a geospatial index for lat/long, an inverted index for full text search and a b-tree index for category search. Postgres/MySQL plugins for geospatial and inverted indexes are noted as an alternative.

### Database replication

**Decision:** Postgres master with replica (slave) databases.

## Related fundamentals

- [Elasticsearch](../fundamentals/databases/elasticsearch.md) · Fundamentals
- [SQL databases](../fundamentals/databases/sql.md) · Fundamentals
- [Scaling reads](../patterns/scaling-reads.md) · Patterns
- [Dealing with contention](../patterns/contention.md) · Patterns

<!-- BEGIN GENERATED: nav -->

---

← [Top K Most Viewed Videos](top-k.md) · [Solutions](README.md) · [Instagram](instagram.md) →

<!-- END GENERATED: nav -->
