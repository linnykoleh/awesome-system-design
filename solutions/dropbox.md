<!--
title: Design Dropbox
short: Dropbox
category: collaboration
board: dropbox
patterns: pre-signed URLs; chunked / multipart upload; event streaming (Kafka)
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › Dropbox

<!-- END GENERATED: breadcrumb -->

# Design Dropbox

A file storage and sync service where clients upload and download files in resumable chunks directly to S3 through pre-signed URLs, while a file service keeps metadata in a database and publishes change events that a sync service turns into getChanges() for other devices.

**Patterns:** API gateway · load balancer · rate limiting · authentication & authorization (JWT/OAuth) · object storage · pre-signed URLs · chunked / multipart upload · event streaming (Kafka) · sharding / partitioning

[![Dropbox architecture diagram](../excalidraw/images/dropbox.png)](../excalidraw/images/dropbox.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Fdropbox.excalidraw) · [Download .excalidraw](../excalidraw/dropbox.excalidraw)

## Functional requirements

- Upload a file to remote storage
- Download a file from remote storage
- Automatically sync files across devices

## Out of scope

- Implementation of blob storage

## Non-functional requirements

- High availability >> strong consistency (after a file is uploaded, a downloaded file could be stale)
- Low latency upload/download
- Support large files up to 50GB (resumable upload)
- High data integrity (sync accuracy)

## Core entities

- File (raw bytes)
- FileMetadata
- User

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `POST` | `/api/v1/files` | Upload a file to remote storage: create the file metadata | Auth: `JWT \| token`<br>Body: `{ name, size, chunk }`<br>Returns: FileMetadata |
| `PUT` | `{pre_signed_url}` | Upload file bytes directly to blob storage | Body: `byte[]` |
| `GET` | `/api/v1/{file_id}` | Download a file from remote storage | Auth: `JWT \| token` |
| `GET` | `/api/v1/changes?since={timestamp}` | Automatically sync files across devices | Auth: `JWT \| token`<br>Returns: FileMetadata\[\] |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **File metadata** | fileId · name · type · size · userId · link · status: started \| finished · creationTimeStamp · updatedTimeStamp | DB |
| **Chunks** | fileId · chunkId · status · link | DB |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **Client app** | Client with a local db and a local folder; uploads files by chunks and downloads them directly from blob storage. Mobiles have an API to watch changes on the local directory |  |
| **API Gateway** | Auth, load balancing, rate limiting |  |
| **File service** | Handles upload(file, metadata) and download(fileId), creates pre-signed URLs, stores metadata and publishes events about file changes (drawn as several instances; the shape underneath is labelled "Upload file service") |  |
| **Blob storage** | Stores file bytes and sends updates on file uploads to the file service | S3 |
| **DB** | Stores file and chunk metadata |  |
| **events** | Stream of file change events, partitioned by userId, folderId |  |
| **Sync service** | Subscribes to file change events, checks changes in the DB and serves getChanges() (drawn as several instances; the shape underneath is labelled "Status service") |  |

### Flows

<sub>→ one way · ↔ both ways · ⇢ dashed line in the diagram</sub>

- **Client app** ↔ **API Gateway**
- **API Gateway** ↔ **File service**: upload(file, metadata), download(fileId)
- **Client app** ⇠⇢ **Blob storage**: resumable download/upload directly to blob storage; upload file by chunks
- **File service** ↔ **Blob storage**: create pre-signed URL
- **Blob storage** → **File service**: send updates on files upload
- **File service** ↔ **DB**: metadata
- **File service** ⇢ **events**: publish events about files changes
- **events** ⇢ **Sync service**: subscribe to event changes
- **Sync service** ↔ **DB**: check changes
- **Sync service** ↔ **API Gateway**: getChanges()

## Deep dives & trade-offs

### Large file upload

**Decision:** Upload files by chunks directly to blob storage (resumable) with pre-signed URLs created by the file service; each chunk has its own record (fileId, chunkId, status, link).

### Upload status

**Decision:** File metadata carries status started \| finished, and blob storage sends updates on file uploads back to the file service.

### Syncing changes across devices

**Decision:** Options for file consistency: 1. polling the DB, 2. an event bus with a cursor. The diagram has the file service publish change events (partitioned by userId, folderId) that the sync service subscribes to, while clients call getChanges() / GET /changes?since={timestamp}.

## Related fundamentals

- [Real-time updates](../patterns/real-time-updates.md) · Patterns
- [Queues and Kafka](../fundamentals/queues-and-kafka.md) · Fundamentals
- [Proxies and load balancing](../fundamentals/proxies-and-load-balancing.md) · Fundamentals
- [Long-running tasks](../patterns/long-running-tasks.md) · Patterns

## Related notes

- [Dropbox](../case-studies/dropbox.md) · Case study
- [Google Drive](../case-studies/google-drive.md) · Case study
- [Object storage (S3)](../case-studies/object-storage.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

← [Online Chess](online-chess.md) · [Solutions](README.md) · [Google Docs](google-docs.md) →

<!-- END GENERATED: nav -->
