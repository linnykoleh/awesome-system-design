<!--
title: Design a News Feed
short: News Feed
category: social
board: news-feed
patterns: fan-out on write; fan-out on read; denormalization
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › News Feed

<!-- END GENERATED: breadcrumb -->

# Design a News Feed

A news feed that precomputes each user's feed into a Redis cache through a post-creation queue and feed workers, and merges celebrity posts in at read time.

**Patterns:** API gateway · load balancer · rate limiting · authentication & authorization (JWT/OAuth) · CDN · message queue · worker pool · fan-out on write · fan-out on read · denormalization

[![News Feed architecture diagram](../excalidraw/images/news-feed.png)](../excalidraw/images/news-feed.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Fnews-feed.excalidraw) · [Download .excalidraw](../excalidraw/news-feed.excalidraw)

## Functional requirements

- Create a post
- Follow users
- View the feed

## Non-functional requirements

- Availability >> consistency
- Low latency for posting and viewing (\~500ms)
- 2B users

## Core entities

- Post
- User
- Follow
- Feed

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `POST` | `/api/v1/post` | Create a post | Auth: `JWT \| userToken`<br>Body: `{ photo, description }`<br>Returns: 201 |
| `PUT` | `/api/v1/users/follow/{userId}` | Follow a user | Auth: `JWT \| userToken`<br>Returns: 201 |
| `GET` | `/api/v1/feed?pageSize={}&pageNum={}` | View the feed | Returns: 200 { posts: Post\[\], nextCursor } |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **Posts table** | id (pk) · content · creatorId · createdTime | NoSQL Database |
| **Follow table** | userFollowing (pk) · userFollowed · createdTime · isCelebrity | NoSQL Database |
| **Precomputed feed table** | feedId (pk) · userId · createdTime · postId | Feed cache (Redis) |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **User** | Client |  |
| **API Gateway** | Load balancing, rate limiting, auth |  |
| **CDN** | Used for statics (images, js) |  |
| **Post Service** | Creates posts and publishes them to the post create queue |  |
| **Follow Service** | Handles follows |  |
| **Feed Service** | Serves the feed from the feed cache and merges celebrity posts |  |
| **Post create queue** | Buffers new posts for feed workers |  |
| **Feed workers** | Write pre-computed feeds into the feed cache |  |
| **NoSQL Database** | Stores posts and follows | NoSQL |
| **Feed cache** | Pre-computed feed per user | Redis |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **User** ↔ **API Gateway**
- **User** ↔ **CDN**
- **CDN** ↔ **Feed Service**
- **API Gateway** → **Post Service**: create post
- **API Gateway** → **Follow Service**: follow users
- **API Gateway** → **Feed Service**: view feed
- **Post Service** ↔ **NoSQL Database**
- **Follow Service** ↔ **NoSQL Database**
- **Post Service** → **Post create queue**
- **Post create queue** → **Feed workers**
- **Feed workers** → **Feed cache (Redis)**
- **Feed Service** → **Feed cache (Redis)**: read feed
- **Feed Service** → **NoSQL Database**: merge celebrities posts

## Deep dives & trade-offs

### Pre-computed feed

**Decision:** Generate a pre-computed feed for every user: new posts go to a post create queue, and feed workers write them into the Redis feed cache.

### Celebrity posts

**Decision:** Celebrities are flagged (isCelebrity in the Follow table); the Feed Service merges celebrity posts from the database into the feed.

## Related fundamentals

- [Caching](../fundamentals/caching.md) · Fundamentals
- [NoSQL databases](../fundamentals/databases/nosql.md) · Fundamentals
- [Queues and Kafka](../fundamentals/queues-and-kafka.md) · Fundamentals
- [CDN](../fundamentals/cdn.md) · Fundamentals
- [Scaling reads](../patterns/scaling-reads.md) · Patterns
- [Scaling writes](../patterns/scaling-writes.md) · Patterns

## Related notes

- [News feed system](../case-studies/news-feed.md) · Case study
- [Reddit home feed](../case-studies/reddit-feed.md) · Case study
- [Instagram](../case-studies/instagram.md) · Case study
- [Twitter API](../case-studies/twitter-api.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

← [News Aggregator](news-aggregator.md) · [Solutions](README.md) · [Strava](strava.md) →

<!-- END GENERATED: nav -->
