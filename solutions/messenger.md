<!--
title: Design a Messenger
short: Messenger
category: messaging
board: messenger
patterns: WebSockets; pub/sub; connection registry (user -> server hash)
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › Messenger

<!-- END GENERATED: breadcrumb -->

# Design a Messenger

A chat service for 1B users where stateful chat servers hold websocket connections, route messages to each other through Redis Pub/Sub using a user-to-server hash, keep an inbox table for offline delivery, and upload media straight to blob storage with pre-signed URLs.

**Patterns:** API gateway · load balancer · rate limiting · authentication & authorization (JWT/OAuth) · WebSockets · pub/sub · object storage · pre-signed URLs · chunked / multipart upload · presence / heartbeats · scheduler / delayed jobs · data retention / deletion (GDPR) · inbox table for offline delivery · connection registry (user -> server hash)

[![Messenger architecture diagram](../excalidraw/images/messenger.png)](../excalidraw/images/messenger.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Fmessenger.excalidraw) · [Download .excalidraw](../excalidraw/messenger.excalidraw)

> [!NOTE]
> This board includes pasted third-party illustrations or screenshots; they are not covered by this repository's license.

## Functional requirements

- Start group chat.
- Send/receive message.
- Send/receive media.
- Access messages after I've been offline.
- Friends online/offline status.

## Out of scope

- Audio/video calling.
- Bots.

## Non-functional requirements

- Availability >> consistency.
- Delivered with low latency (\~500ms).
- 1B users.
- Messages not stored unnecessarily (privacy).
- Highly available.
- Scalable for future growth.

## Estimates

- 1B \* 100 messages per day = 100B messages per day
- 1Kb per message
- 1Kb \* 100B = 100 Tb

## Core entities

- User
- Message
- Chat
- Inbox

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `POST` | `/api/v1/ws/handshake` | Websocket handshake. | Returns: 200, 404 |
| `WS` | `createGroupChat()` | Start group chat (websocket command). |  |
| `WS` | `sendMessage()` | Send message (websocket command). |  |
| `WS` | `receiveMessage()` | Receive message (websocket command). |  |
| `WS` | `sendMedia()` | Send media (websocket command). |  |
| `WS` | `receiveMedia()` | Receive media (websocket command). |  |
| `WS` | `receiveMessages()` | Access messages after being offline (websocket command). |  |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **Chat** | id (pk) · name · description | Database (SQL/NoSQL) |
| **ChatParticipant** | chatId · participantId | Database (SQL/NoSQL) |
| **Attachment** | id (pk) · url · status | Database (SQL/NoSQL) |
| **Status** | userId · status: online \| offline | Database (SQL/NoSQL) |
| **Message** | id (pk) · content · creatorId · createdTimestamp | Database (SQL/NoSQL) |
| **Inbox** | recipientId · messageId | Database (SQL/NoSQL) |
| **user\_connections** | userId -> serverId (e.g. "user123": "server-1") | Redis hash |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **User** | Client; uploads media directly to blob storage |  |
| **API Gateway** | HTTP load balancing, rate limiting, auth; L4 load balancer (TCP connection) to support websocket full duplex communication |  |
| **Chat server** | Stateful server holding users' websocket connections; handles chat commands and generates pre-signed URLs |  |
| **Redis Pub/Sub** | Server-to-server message routing, one channel per chat server; at-most-once delivery | Redis |
| **Database** | Stores chats, participants, messages, attachments, status and inbox | SQL/NoSQL |
| **Blob storage** | Stores media | S3, GCP |
| **Cleanup messages service** | Cron job that cleans messages and media | Cron job |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **User** ↔ **API Gateway**
- **API Gateway** ↔ **Chat server**: createGroupChat, sendMessage, receiveMessage, receiveMessages, sendMedia, receiveMessage, receiveUserStatus
- **Chat server** ↔ **Database**: save messages, read messages, update media metadata, save to inbox for durability
- **Chat server** ↔ **Blob storage**: generate pre-signed url
- **User** ↔ **Blob storage**: http resumable upload
- **Chat server** ↔ **Redis Pub/Sub**
- **Cleanup messages service** ↔ **Database**: clean messages
- **Cleanup messages service** ↔ **Blob storage**: clean media

## Deep dives & trade-offs

### Routing messages between chat servers

**Decision:** Redis Pub/Sub with one channel per chat server plus a Redis hash user\_connections (userId -> serverId). On connection the server registers the user in the hash; to send, look up the recipient's server and publish to that server's channel, which forwards the message to the recipient's websocket.

**Why:** Redis Pub/Sub enables real-time server-to-server message routing, and only the specific chat server holding the recipient receives the message.

### Message durability and offline users

**Decision:** Messages are saved to an Inbox table; if the user is offline the message waits in the Inbox.

**Why:** Pub/Sub is "at most once" delivery with no guarantees if the subscriber is offline, so durability is handled by the Inbox table and offline users receive messages when they reconnect.

### Media upload

**Decision:** Chat server generates a pre-signed URL; the client uploads directly to blob storage (S3, GCP) with HTTP resumable upload; the chat server updates media metadata.

### Load balancing websockets

**Decision:** API gateway includes an L4 (TCP connection) load balancer.

**Why:** To support websocket full duplex communication.

### Cleanup of messages and media

**Decision:** A cron job cleans messages from the database and media from blob storage.

## Related fundamentals

- [Real-time updates](../patterns/real-time-updates.md) · Patterns
- [Proxies and load balancing](../fundamentals/proxies-and-load-balancing.md) · Fundamentals
- [Queues and Kafka](../fundamentals/queues-and-kafka.md) · Fundamentals

## Related notes

- [Chat system](../case-studies/chat-system.md) · Case study
- [Facebook Messenger](../case-studies/facebook-messenger.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

← [Live Comments](live-comments.md) · [Solutions](README.md) · [Online Chess](online-chess.md) →

<!-- END GENERATED: nav -->
