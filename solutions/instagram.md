<!--
title: Design Instagram
short: Instagram
category: social
board: instagram
patterns: fan-out on write; fan-out on read; pre-signed URLs
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › Instagram

<!-- END GENERATED: breadcrumb -->

# Design Instagram

Lets 500M DAU post photos and videos, follow people and load a chronological feed, with a feed latency target under 500 ms. Media is uploaded straight to S3 with pre-signed URLs, and feeds use a hybrid fan-out: on write for users under 100k followers, on read for celebrities.

**Patterns:** API gateway · load balancer · rate limiting · authentication & authorization · fan-out on write · fan-out on read · message queue · worker pool · sharding / partitioning · object storage · pre-signed URLs · chunked / multipart upload · media transcoding pipeline · CDN

[![Instagram architecture diagram](../excalidraw/images/instagram.png)](../excalidraw/images/instagram.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Finstagram.excalidraw) · [Download .excalidraw](../excalidraw/instagram.excalidraw)

## Functional requirements

- Create posts with photos/videos and caption
- Follow other users
- See a chronological feed of posts from users they follow

## Out of scope

- Commenting and liking

## Non-functional requirements

- Scalable to 500M DAU
- Availability >> consistency for post creation
- Low latency feed loading (&lt; 500 ms)
- Low latency media delivery (&lt; 500 ms)

## Estimates

- 500M DAU

## Core entities

- User
- Post
- Media (photo/videos)
- Follow
- Feed

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `POST` | `/api/v1/posts` | Create a post with photos/videos and caption | Auth: `JWT \| token`<br>Body: `{ description }`<br>Returns: {postId, upload\_url} (200) |
| `PUT` | `/{upload_media_url}` | Upload the media bytes to the returned pre-signed URL | Auth: `JWT \| token`<br>Body: `byte[]` |
| `POST` | `/api/v1/follow` | Follow another user | Auth: `JWT \| token`<br>Body: `{ followedId }`<br>Returns: 200 |
| `GET` | `/api/v1/feeds?size&page` | Get the chronological feed of posts from followed users | Auth: `JWT \| token`<br>Returns: Feed |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **Posts table** | id (pk) · userId · mediaUrl · description · createdAt · ... | DB (Postgres), partitioning by userId |
| **Followers table** | followerId (index) · followedId · createdId | DB (Postgres), partitioning by userId |
| **Feed** | SORTED SET userId: postId\[\] · postId: Post | Precomputed feed cache, sharded by userId |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **User** | Client that calls the API, uploads media and downloads media from the CDN |  |
| **API Gateway** | Load balancing, auth, rate limiting |  |
| **Follower Service** | Handles follow() |  |
| **Post/Feed Service** | Creates posts, issues pre-signed upload URLs, reads feeds |  |
| **DB** | Posts and followers, partitioned by userId | Postgres |
| **Precomputed feed cache** | Per-user feed as a sorted set of postIds, sharded by userId |  |
| **Queue** | Fan-out jobs, partitioned by postId |  |
| **Feed fanout Workers** | Read posts from the queue and add them to followers' precomputed feeds |  |
| **Blob storage** | Stores photos and videos | S3 |
| **Media transcoding services** | Transcode uploads into 1080, 720, 560, ... renditions |  |
| **CDN** | Caches media for global distribution |  |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **User** ↔ **API Gateway**: http
- **User** → **CDN**: download media
- **User** ↔ **Blob storage**: multipart resumable upload media by pre-signed url
- **API Gateway** ↔ **Follower Service**: follow()
- **API Gateway** ↔ **Post/Feed Service**: createPost()
- **Follower Service** ↔ **DB**: follow()
- **Post/Feed Service** ↔ **DB**: savePostMetadata(); updatePost()
- **Post/Feed Service** ↔ **Blob storage**: create pre-signed url
- **Post/Feed Service** ↔ **Precomputed feed cache**: getFeed(); updatePost()
- **Post/Feed Service** → **Queue**: addPostsToUsersFeed()
- **Feed fanout Workers** → **Queue**: read posts
- **Feed fanout Workers** ↔ **DB**: get post by id
- **Feed fanout Workers** → **Precomputed feed cache**: add posts to feed
- **Blob storage** → **Media transcoding services**: send upload notification
- **Media transcoding services** → **Blob storage**: upload transcoded media
- **Media transcoding services** → **DB**: save media metadata
- **Blob storage** → **CDN**: global media distribution

## Deep dives & trade-offs

### Feed generation

**Decision:** Rejected: simple feed generation (get everyone they follow, get their posts, merge and sort, return). Chosen: high-load precomputed feed (fan-out on write): every user has a feed cache; on a new post, get all followers and add the post to their precomputed feed

### Celebrities

**Decision:** Fan-out on write for everyone with &lt; 100k followers; fan-out on read for everyone with > 100k followers, adding celebrities' posts to the feed on the fly

### Media upload

**Decision:** Post/Feed Service creates a pre-signed URL; the client uploads media straight to S3 with multipart resumable upload

### Media processing

**Decision:** S3 sends an upload notification to media transcoding services (1080, 720, 560, ...), which upload transcoded media back to S3 and save media metadata to the DB

### Media delivery

**Decision:** CDN caches media and distributes it globally from blob storage

### Partitioning

**Decision:** Postgres partitioned by userId; feed cache sharded by userId; fan-out queue partitioned by postId

## Related fundamentals

- [Interview framework](../playbook/framework.md) · Interview playbook
- [CDN](../fundamentals/cdn.md) · Fundamentals
- [Caching](../fundamentals/caching.md) · Fundamentals
- [Queues and Kafka](../fundamentals/queues-and-kafka.md) · Fundamentals
- [SQL databases](../fundamentals/databases/sql.md) · Fundamentals
- [Scaling reads](../patterns/scaling-reads.md) · Patterns
- [Scaling writes](../patterns/scaling-writes.md) · Patterns

## Related notes

- [Instagram](../case-studies/instagram.md) · Case study
- [Instagram #2](../case-studies/instagram-2.md) · Case study
- [News feed system](../case-studies/news-feed.md) · Case study
- [Reddit home feed](../case-studies/reddit-feed.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

← [Yelp](yelp.md) · [Solutions](README.md) · [News Aggregator](news-aggregator.md) →

<!-- END GENERATED: nav -->
