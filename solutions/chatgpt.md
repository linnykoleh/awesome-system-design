<!--
title: Design ChatGPT
short: ChatGPT
category: messaging
board: chatgpt
patterns: server-sent events (SSE); LLM inference serving; Redis Streams token log (resumable stream)
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › ChatGPT

<!-- END GENERATED: breadcrumb -->

# Design ChatGPT

A chat service that streams LLM responses over SSE: inference workers append tokens to a per-run Redis Stream, so any stateless Chat Service instance can resume a dropped connection from the last-seen entry.

**Patterns:** API gateway · load balancer · rate limiting · authentication & authorization (JWT/OAuth) · server-sent events (SSE) · message queue · worker pool · LLM inference serving · Redis Streams token log (resumable stream) · priority / tier-aware queue

[![ChatGPT architecture diagram](../excalidraw/images/chatgpt.png)](../excalidraw/images/chatgpt.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Fchatgpt.excalidraw) · [Download .excalidraw](../excalidraw/chatgpt.excalidraw)

## Functional requirements

- Users should be able to start a new chat
- Users should be able to send a prompt in a chat and receive an AI-generated response
- Users should be able to view past chats and resume a conversation with chat context

## Non-functional requirements

- Low latency on response (\~500ms)
- A full response can take up to 30 sec to finish
- Prioritize high availability over strong consistency for chat state
- 200M DAU
- 20K prompts/sec at peak

## Core entities

- User
- Chat
- Message

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `POST` | `/api/v1/chats` | Start a new chat | Auth: `JWT`<br>Returns: chatId |
| `POST` | `/api/v1/chats/{chatId}/messages` | Send a prompt in a chat and receive an AI-generated response | Auth: `JWT`<br>Body: `{ content }`<br>Returns: Message (streamed via SSE) |
| `GET` | `/api/v1/chats?page&size` | View past chats | Auth: `JWT`<br>Returns: Chat\[\] |
| `GET` | `/api/v1/chats/{chatId}/messages?page&size` | Resume a conversation with chat context | Auth: `JWT`<br>Returns: Messages\[\] |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **Chat table** | id (pk) · name · createdAt · modifiedAt · ... | DB (Postgres) |
| **Message table** | id (pk) · chatId (fk) · role · content · ... | DB (Postgres) |
| **Generation table** | runId (pk) · chatId · messageId · ... | DB (Postgres) |
| **Redis Stream run:{runId}** | generated tokens appended with XADD | Redis Stream |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **User (Web client)** | Sends requests over HTTP and receives the streamed response over SSE |  |
| **API Gateway** | The entry point for all client requests: load balancing, auth, rate limiting |  |
| **Chat Service (stateless)** | Reads chats and messages, creates runId, enqueues the prompt, reads the token stream and forwards it over SSE |  |
| **DB** | Stores chats, messages and generations | Postgres |
| **Priority Queue** | Holds generation requests (prompt + runId); tier-aware, paid users get higher priority |  |
| **Workers** | Take requests from the queue and batch them to the Inference Service |  |
| **Inference Service (model workers)** | Treated as a black box; runs the prompt through the model and compacts the history (summarization or truncation) | LLM |
| **Redis Stream (run: {runId})** | Per-run stream of generated tokens | Redis Streams (XADD / XREAD) |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **User (Web client)** → **API Gateway**: http
- **API Gateway** → **User (Web client)**: SSE forwards response
- **API Gateway** ↔ **Chat Service**
- **Chat Service** ↔ **DB (Postgres)**: read chats, read messages, create runId
- **Chat Service** → **Priority Queue**: request (prompt + runId)
- **Priority Queue** → **Workers**
- **Workers** → **Inference Service**: batching
- **Inference Service** → **Redis Stream**: append token (XADD)
- **Redis Stream** → **Chat Service**: read from (XREAD) last sequence

## Deep dives & trade-offs

### Streaming tokens and reconnects

**Decision:** The Inference Service XADDs each token to a per-runId Redis Stream; any Chat Service instance does a blocking XREAD from the start (fresh connection) or from the client's last-seen entry ID (reconnect) and forwards entries down the SSE connection.

**Why:** Written in the flow: if the connection drops, the browser reconnects to any Chat Service instance, which replays from the last-seen ID before continuing live, so the Chat Service can stay stateless.

### Asynchronous generation

**Decision:** The Chat Service persists the user message and runId, returns the runId to the client right away, and hands the prompt and runId to the Inference Service via a queue.

### Tier-aware prioritization

**Decision:** The queue is a priority queue that is tier-aware.

**Why:** Paid users get higher priority.

### Batching to the model

**Decision:** Workers pull from the queue and send requests to the Inference Service in batches.

### Context management

**Decision:** The Inference Service compacts the chat history by summarization or truncation.

## Related fundamentals

- [Real-time updates](../patterns/real-time-updates.md) · Patterns
- [Long-running tasks](../patterns/long-running-tasks.md) · Patterns
- [Queues and Kafka](../fundamentals/queues-and-kafka.md) · Fundamentals
- [Proxies and load balancing](../fundamentals/proxies-and-load-balancing.md) · Fundamentals
- [SQL databases](../fundamentals/databases/sql.md) · Fundamentals
- [Interview framework](../playbook/framework.md) · Interview playbook

## Related notes

- [Chat system](../case-studies/chat-system.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

← [YouTube](youtube.md) · [Solutions](README.md) · [Group Messenger](messenger-group.md) →

<!-- END GENERATED: nav -->
