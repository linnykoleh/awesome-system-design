<!--
title: Design Google Docs
short: Google Docs
category: collaboration
board: google-docs
patterns: WebSockets; OT / CRDT; service discovery (ZooKeeper)
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › Google Docs

<!-- END GENERATED: breadcrumb -->

# Design Google Docs

Supports concurrent document editing over WebSockets by routing all editors of a document to a stateful Document Service (located via ZooKeeper) that orders and transforms edits with operational transformation, storing operations in Cassandra with a compaction service writing to blob storage.

**Patterns:** API gateway · load balancer · rate limiting · authentication & authorization (JWT/OAuth) · WebSockets · OT / CRDT · object storage · service discovery (ZooKeeper) · sticky sessions

[![Google Docs architecture diagram](../excalidraw/images/google-docs.png)](../excalidraw/images/google-docs.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Fgoogle-docs.excalidraw) · [Download .excalidraw](../excalidraw/google-docs.excalidraw)

> [!NOTE]
> This board includes pasted third-party illustrations or screenshots; they are not covered by this repository's license.

## Functional requirements

- Users should be able to create new documents
- Users should be able to edit documents
- Users should be able to view/edit documents concurrently
- Users should be able to view the cursor or position of other users

## Non-functional requirements

- Availability >> consistency (note on the diagram: strong consistency - every read returns latest write)
- Durable documents
- Low latency on updates (&lt; 100ms)
- Eventual consistency of edits

## Estimates

- 100M users DAU
- 100 editors per document

## Core entities

- Document
- User
- Edit
- Cursor

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `POST` | `/api/v1/docs` | Create a new document | Auth: `JWT \| userToken \| sessionToken`<br>Body: `{ title }`<br>Returns: { docId } |
| `WS` | `/docs/{docId}` | Edit the document (client sends operations) | Body: `SEND { type: "insert" \| "delete", ... }` |
| `WS` | `/docs/{docId}` | Concurrent view/edit (client receives updates) | Returns: RECV { type: "update", ... } |
| `WS` | `/docs/{docId}` | View the cursor or position of other users (payload on the diagram repeats the edit message) | Body: `SEND { type: "insert" \| "delete", ... }` |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **Documents table** | id (pk) · title | DB (Postgres) |
| **Operation table** | documentId (pk) · timestamp · data | Document Operation DB (Cassandra) |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **User** | Client connecting over HTTP and WebSocket |  |
| **API Gateway** | Auth, load balancing, rate limiting, sticky session |  |
| **Document Metadata Service** | Stateless; creates documents (createDocument()) over HTTP |  |
| **DB** | Stores document metadata | Postgres |
| **Document Service** | Stateful; handles edit(), view(), cursor() over WebSocket and transforms operations |  |
| **Document Operation DB** | Stores document operations; high write volume | Cassandra |
| **ZooKeeper** | Server lookups for the Document Service | ZooKeeper |
| **Compaction Service** | Works between the operation DB and blob storage |  |
| **Blob storage** | Stores data written by the Compaction Service |  |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **User** ↔ **API Gateway**: http, ws
- **API Gateway** ↔ **Document Metadata Service**: HTTP - createDocument()
- **Document Metadata Service** ↔ **DB**
- **API Gateway** ↔ **Document Service**: WS - edit() - view() - cursor()
- **Document Service** ↔ **Document Operation DB**
- **Document Service** → **Document Service**: Transform Operations
- **ZooKeeper** ↔ **Document Service**
- **Document Service** ↔ **Compaction Service**
- **Compaction Service** ↔ **Blob storage**
- **Compaction Service** ↔ **Document Operation DB**

## Deep dives & trade-offs

### Collaborative editing: OT vs CRDT

**Decision:** Collect all edits to a document on a single server and transform each edit, in batches, against the edits that came before it (OT); the Document Service has a "Transform Operations" loop.

**Why:** Written: OT requires a central server that provides a final ordering of operations; this scales to a small number of collaborators, which the non-functional requirements (100 editors per document) allow. OT is tricky to implement correctly. CRDTs represent edits as operations that can be applied in any order with the same result and remove the need for a central server.

### OT vs CRDT comparison (embedded image)

**Decision:** OT: requires a central server, better control over conflicts, higher performance. CRDT: great for offline applications, no control over conflicts, memory intensive.

**Why:** Comparison table shown on the diagram; an embedded example shows that without OT concurrent INSERT(5, ", world") and DELETE(6) diverge ("Hello world!" vs "Hello, world"), while with OT the delete is transformed to DELETE(13) and both users converge on "Hello, world".

### Real-time transport

**Decision:** WebSocket between clients and the Document Service.

**Why:** Decision tree on the diagram: not latency sensitive -> simple polling; latency sensitive but not frequent bi-directional -> SSE; frequent bi-directional and peer-to-peer audio/video -> WebRTC; otherwise -> WebSocket.

### Routing editors to the same server

**Decision:** The API Gateway uses sticky sessions and ZooKeeper is used for server lookups of the stateful Document Service.

### Storage split

**Decision:** Document metadata in Postgres; document operations in Cassandra.

**Why:** Written: the operation DB has a "high write volume".

### Compaction

**Decision:** A Compaction Service reads/writes the operation DB and blob storage.

## Related fundamentals

- [Operational transformation](../fundamentals/operational-transformation.md) · Fundamentals
- [Real-time updates](../patterns/real-time-updates.md) · Patterns
- [Cassandra](../fundamentals/databases/cassandra.md) · Fundamentals
- [SQL vs NoSQL](../fundamentals/databases/sql-vs-nosql.md) · Fundamentals
- [Proxies and load balancing](../fundamentals/proxies-and-load-balancing.md) · Fundamentals

## Related notes

- [Google Docs](../case-studies/google-docs.md) · Case study
- [Chat system](../case-studies/chat-system.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

← [Dropbox](dropbox.md) · [Solutions](README.md) · [LeetCode](leetcode.md) →

<!-- END GENERATED: nav -->
