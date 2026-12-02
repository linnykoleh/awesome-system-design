<!--
title: Design YouTube
short: YouTube
category: social
board: youtube
patterns: pre-signed URLs; media transcoding pipeline; adaptive bitrate streaming (HLS/DASH)
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › YouTube

<!-- END GENERATED: breadcrumb -->

# Design YouTube

A video upload and streaming service where clients upload large videos in chunks straight to blob storage with pre-signed URLs, an upload notification queues a transcoding service that fans out to per-resolution transcoders and audio, and viewers stream from blob storage behind a CDN using HLS, DASH or MSS.

**Patterns:** CDN · API gateway · load balancer · rate limiting · authentication & authorization (JWT/OAuth) · object storage · pre-signed URLs · chunked / multipart upload · message queue · media transcoding pipeline · adaptive bitrate streaming (HLS/DASH)

[![YouTube architecture diagram](../excalidraw/images/youtube.png)](../excalidraw/images/youtube.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Fyoutube.excalidraw) · [Download .excalidraw](../excalidraw/youtube.excalidraw)

## Functional requirements

- Users can upload videos
- Users can watch/stream videos

## Non-functional requirements

- Highly available for watching
- Eventual consistency for video uploads
- Support uploading and streaming large videos
- Low latency for streaming (&lt; 500ms), even with low bandwidth
- Scalable to 1M uploads per day
- 100M views per day

## Estimates

- Up to 1M uploads/day
- 100M DAU
- Max video size of 256GB

## Core entities

- Video (raw)
- Video Metadata
- User

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `POST` | `/api/v1/videos/upload` | Upload a video (create its metadata) | Auth: `JWT \| userToken`<br>Body: `{ Video Metadata }` |
| `PUT` | `/{pre-signed url}` | Upload the video by chunks with a pre-signed URL | Body: `{ VideoChunk }` |
| `GET` | `/api/v1/videos/{videoId}` | Watch/stream a video | Auth: `JWT \| userToken`<br>Returns: Video & VideoMetadata |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **Video table** | id · name · description · status: pending · uploadUrl · transcodedFilesUrl\[\] · manifestUrl | Database (SQL/NoSQL) |
| **User table** | id · name · email · ... | Database (SQL/NoSQL) |
| **Blob storage contents** | original videos · transcoded videos · streaming manifest · audios | Blob storage |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **User** | Uploads videos by chunks (PUT /presignedurl) and streams videos |  |
| **CDN** | Holds popular videos |  |
| **API Gateway** | Load balancing, rate limiting, auth |  |
| **Video service** | Stateless; handles upload and get video for streaming, stores video metadata, generates pre-signed URLs and starts transcoding | Streaming protocols: HLS, DASH, MSS |
| **Database** | Stores video and user metadata | SQL/NoSQL |
| **Blob storage** | Stores original videos, transcoded videos, streaming manifests and audio; notifies the video service on upload status |  |
| **Queue** | Holds transcoding jobs |  |
| **Transcoding service** | Transcodes videos to many other resolutions for streaming and stores the results and their metadata |  |
| **Transcoders (240p, 480p, 720p, 1080p, 2k, 4k)** | One transcoder per output resolution |  |
| **Audios** | Audio track processing |  |

### Flows

<sub>→ one way · ↔ both ways · ⇢ dashed line in the diagram</sub>

- **User** ↔ **CDN**
- **CDN** ↔ **API Gateway**
- **API Gateway** ↔ **Video service**: upload; get video for streaming
- **Video service** ↔ **Database**: store original video metadata
- **Video service** → **Blob storage**: generate pre-signed URL
- **Blob storage** → **Video service**: notification on upload status
- **User** ⇠⇢ **Blob storage**: 1\. uploading by chunks using pre-signed URL (multipart/resumable upload); 2. stream directly from blob storage
- **Video service** → **Queue**: start transcoding when video is uploaded
- **Queue** → **Transcoding service**
- **Transcoding service** → **Blob storage**: store transcoded videos
- **Transcoding service** → **Database**: store transcoded videos metadata
- **Transcoding service** → **Transcoder 240p**
- **Transcoding service** → **Transcoder 480p**
- **Transcoding service** → **Transcoder 720p**
- **Transcoding service** → **Transcoder 1080p**
- **Transcoding service** → **Transcoder 2k**
- **Transcoding service** → **Transcoder 4k**
- **Transcoding service** ↔ **Audios**

## Deep dives & trade-offs

### Uploading large videos

**Decision:** Clients upload by chunks directly to blob storage with pre-signed URLs from the video service (multipart/resumable upload); blob storage notifies the video service on upload status.

### Transcoding

**Decision:** When a video is uploaded, the video service puts a job on a queue; the transcoding service fans out to transcoders for 240p, 480p, 720p, 1080p, 2k, 4k and audio, stores outputs in blob storage and their metadata in the database.

**Why:** Written: transcode videos to many other resolutions for streaming.

### Streaming

**Decision:** Stream with HLS, DASH or MSS directly from blob storage, using a streaming manifest stored there, with a CDN holding popular videos.

## Related fundamentals

- [CDN](../fundamentals/cdn.md) · Fundamentals
- [Queues and Kafka](../fundamentals/queues-and-kafka.md) · Fundamentals
- [Long-running tasks](../patterns/long-running-tasks.md) · Patterns
- [Proxies and load balancing](../fundamentals/proxies-and-load-balancing.md) · Fundamentals

## Related notes

- [Video sharing service](../case-studies/video-sharing.md) · Case study
- [Amazon Prime Video](../case-studies/prime-video.md) · Case study
- [TikTok](../case-studies/tiktok.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

← [Tinder](tinder.md) · [Solutions](README.md) · [ChatGPT](chatgpt.md) →

<!-- END GENERATED: nav -->
