<!--
title: Design a Group Messenger
short: Group Messenger
category: messaging
board: messenger-group
patterns: WebSockets; pub/sub; offline inbox
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › Group Messenger

<!-- END GENERATED: breadcrumb -->

# Design a Group Messenger

Stateful chat servers hold users' WebSocket connections and route messages to each other through Redis Pub/Sub channels, using a Redis user\_connections hash to find the recipient's server and an Inbox table for durability while users are offline; media goes to blob storage through pre-signed URLs.

**Patterns:** API gateway · load balancer · rate limiting · authentication & authorization (JWT/OAuth) · WebSockets · pub/sub · presence / heartbeats · object storage · pre-signed URLs · chunked / multipart upload · scheduler / delayed jobs · data retention / deletion (GDPR) · sticky sessions · offline inbox

[![Group Messenger architecture diagram](../excalidraw/images/messenger-group.png)](../excalidraw/images/messenger-group.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Fmessenger-group.excalidraw) · [Download .excalidraw](../excalidraw/messenger-group.excalidraw)

> [!NOTE]
> This board includes pasted third-party illustrations or screenshots; they are not covered by this repository's license.

## Functional requirements

- Start a group chat
- Send/receive messages
- Send/receive media
- Access messages after I've been offline
- Friends online/offline status
- Groups

## Out of scope

- Audio/video calling
- Bots

## Non-functional requirements

- Availability >> consistency
- Messages delivered with low latency (\~500ms)
- 1B users
- Messages not stored unnecessarily (privacy)
- Highly available
- Scalable for future growth

## Core entities

- User
- Message
- Chat
- Inbox

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `POST` | `/api/v1/ws/handshake` | WebSocket handshake | Returns: 200, 404 |
| `WS` | `createGroupChat()` | Start a group chat |  |
| `WS` | `sendGroupMessage()` | Send a message to a group chat |  |
| `WS` | `sendMessage()` | Send a message |  |
| `WS` | `receiveMessage()` | Receive a message |  |
| `WS` | `sendMedia()` | Send media |  |
| `WS` | `receiveMedia()` | Receive media |  |
| `WS` | `receiveMessages()` | Access messages after I've been offline |  |
| `WS` | `receiveUserStatus` | Receive a user's online/offline status (listed on the gateway-to-chat-server edge) |  |
| `WS` | `createGroup / addMembers / removeMembers` | Group management commands (listed on the gateway-to-chat-server edge) |  |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **Group chat table** | groupChatId · name · description · avatarUrl · createdBy · createdAt · maxMembers · type | Database (SQL/NoSQL) |
| **Group member table** | id · groupChatId · userId · role · joinedAt · lastReadMessageId | Database (SQL/NoSQL) |
| **Chat table** | id (pk) · name · description · type: direct \| group · groupChatId | Database (SQL/NoSQL) |
| **Attachment table** | id (pk) · url · status | Database (SQL/NoSQL) |
| **Inbox table (if the user is offline, the message waits in the Inbox)** | recipientId · messageId | Database (SQL/NoSQL) |
| **Status table** | userId · status: online \| offline | Database (SQL/NoSQL) |
| **Hash "user\_connections"** | userId -> serverId (e.g. "user123": "server-1") | Redis |
| **Hash "group:chat{id}:members"** | set of member userIds (e.g. "user123", "user456", "user789") | Redis |
| **Pub/Sub channels** | "server-1", "server-2", "server-3" · "group:chat123", "group:chat456" | Redis Pub/Sub |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **User** | Client connected over WebSocket |  |
| **API Gateway** | HTTP load balancing, rate limiting, auth, sticky session; L4 load balancer (TCP connection) to support WebSocket full-duplex communication |  |
| **Chat server** | Stateful server holding user WebSocket connections; saves/reads messages, updates media metadata, saves to inbox, generates pre-signed URLs |  |
| **Database** | Stores chats, members, messages, attachments, inbox and status | SQL/NoSQL |
| **Blob storage** | Stores media uploaded by users | S3, GCP |
| **Pub/Sub** | Server-to-server message routing; each chat server subscribes to its own channel | Redis |
| **Cleanup messages service** | Cleans messages and media | Cron job |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **User** ↔ **API Gateway**
- **API Gateway** ↔ **Chat server**: createGroupChat, sendMessage, receiveMessage, receiveMessages, sendMedia, receiveUserStatus, createGroup, addMembers, removeMembers
- **Chat server** ↔ **Database**: save messages; read messages; update media metadata; save to inbox for durability
- **Blob storage** ↔ **Chat server**: generate pre-signed url
- **User** ↔ **Blob storage**: http resumable upload
- **Chat server** → **Pub/Sub**: subscribe server1 / server2 / serverN
- **Pub/Sub** → **Chat server**: publish
- **Cleanup messages service** ↔ **Database**: clean messages
- **Cleanup messages service** ↔ **Blob storage**: clean media

## Deep dives & trade-offs

### Server-to-server routing

**Decision:** Redis Pub/Sub with one channel per chat server (e.g. "server-1"); a Redis hash user\_connections maps each user to the server they are connected to.

**Why:** When sending, look up the recipient's server in user\_connections and publish to that server's channel; only that chat server receives the message and forwards it to the recipient's WebSocket connection.

### On connection

**Decision:** The chat server registers the user in Redis: user\_connections\[userId\] = serverId; at startup each server is already subscribed to its own channel.

**Why:** Any message received on a server's channel is forwarded to the right user's WebSocket connection.

### Durability for offline users

**Decision:** Messages for offline users are written to the Inbox table.

**Why:** Pub/Sub is "at most once" delivery (no guarantee if the subscriber is offline); offline users receive messages from the Inbox when they reconnect.

### WebSocket load balancing

**Decision:** API gateway with sticky sessions plus an L4 load balancer (TCP connection).

**Why:** Supports WebSocket full-duplex communication (stated in the gateway box).

### Media upload

**Decision:** Clients upload media directly to blob storage (S3, GCP) with HTTP resumable upload using a pre-signed URL generated by the chat server.

### Message and media cleanup

**Decision:** A cron-job cleanup service removes messages from the database and media from blob storage.

## Related fundamentals

- [Real-time updates](../patterns/real-time-updates.md) · Patterns
- [Proxies and load balancing](../fundamentals/proxies-and-load-balancing.md) · Fundamentals
- [Caching](../fundamentals/caching.md) · Fundamentals
- [Queues and Kafka](../fundamentals/queues-and-kafka.md) · Fundamentals

## Related notes

- [Chat system](../case-studies/chat-system.md) · Case study
- [Facebook Messenger](../case-studies/facebook-messenger.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

← [ChatGPT](chatgpt.md) · [Solutions](README.md) · [Live Comments](live-comments.md) →

<!-- END GENERATED: nav -->
