<!--
title: Design McDonald's Order Tracking
short: McDonald's Order Tracking
category: marketplaces
board: mcdonalds
patterns: transactional outbox; change data capture (CDC); server-sent events (SSE)
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › McDonald's Order Tracking

<!-- END GENERATED: breadcrumb -->

# Design McDonald's Order Tracking

Order placement and live status for kiosk and mobile clients: orders go through Kafka to payment workers, state changes leave the database through a transactional outbox and Debezium CDC, and reach clients either over SSE or by long polling backed by Redis Pub/Sub.

**Patterns:** API gateway · load balancer · rate limiting · authentication & authorization (JWT/OAuth) · event streaming (Kafka) · worker pool · third-party payment integration (webhooks) · transactional outbox · change data capture (CDC) · server-sent events (SSE) · long polling · pub/sub

[![McDonald's Order Tracking architecture diagram](../excalidraw/images/mcdonalds.png)](../excalidraw/images/mcdonalds.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Fmcdonalds.excalidraw) · [Download .excalidraw](../excalidraw/mcdonalds.excalidraw)

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `POST` | `/orders` | Place an order | Returns: {orderId} |
| `GET` | `/orders/{id}/stream` | Subscribe to order status (SSE variant) | Returns: SSE stream: event: status, data: {ready} |
| `GET` | `/orders/{id}/events` | Wait for order status (long polling variant; held &lt; 30s) | Returns: 200 {state} |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **order.commands** | orderId · userId · items | Kafka |
| **order.events** | OrderCreated · OrderPaid · OrderReady · OrderFailed | Kafka |
| **orders + outbox** | written in one transaction | DB |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **Client** | Kiosk or mobile app that places orders and follows their status |  |
| **API Gateway** | Load balancing, rate limiting, auth |  |
| **Order API (stateless)** | Accepts POST /orders, returns {orderId}, publishes to order.commands |  |
| **Kafka** | Carries order.commands and order.events | Kafka |
| **Order Workers** | Consume order commands, take payment via Stripe, save orders + outbox in one transaction |  |
| **Stripe** | Payment provider | Stripe |
| **DB** | Stores orders and the outbox; Debezium CDC publishes outbox rows to order.events | Debezium CDC |
| **SSE nodes (stateful)** | SSE variant: hold client streams; every node receives every order event and filters by orderId |  |
| **API Nodes - Poll** | Long polling variant: hold GET for &lt; 30s and subscribe to the order channel |  |
| **Events publisher** | Long polling variant: consumes order.events and publishes to channel order:{id} |  |
| **Redis Pub/Sub** | Long polling variant: per-order channels | Redis Pub/Sub |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **Client** → **API Gateway**
- **API Gateway** → **Order API**: POST /orders
- **Order API** → **API Gateway**: {orderId}
- **Order API** → **Kafka**: order.commands {orderId, userId, items}
- **Order Workers** → **Kafka**: consume
- **Order Workers** → **Stripe**: payment
- **Stripe** → **Order Workers**: payment
- **Order Workers** → **DB**: save in one transaction: orders + outbox
- **DB** → **Kafka**: Debezium CDC to order.events
- **Client** → **SSE nodes**: GET /orders/{id}/stream (SSE variant)
- **SSE nodes** → **Kafka**: fan-out order.events: OrderCreated, OrderPaid, OrderReady, OrderFailed (SSE variant)
- **SSE nodes** → **Client**: SSE stream: event: status, data: {ready}
- **Client** → **API Nodes - Poll**: GET /orders/{id}/events (long polling variant)
- **API Nodes - Poll** → **Client**: 200 {state}
- **API Nodes - Poll** → **Redis Pub/Sub**: subscribe
- **Redis Pub/Sub** → **API Nodes - Poll**: publish
- **Events publisher** → **Kafka**: pull order.events: OrderCreated, OrderPaid, OrderReady, OrderFailed
- **Events publisher** → **Redis Pub/Sub**: publish order:{id}

## Deep dives & trade-offs

### Asynchronous order intake

**Decision:** The stateless Order API returns {orderId} and publishes the order to the order.commands topic; Order Workers consume it and take payment via Stripe.

### Reliable event publishing

**Decision:** Order Workers save orders and the outbox in one transaction; Debezium CDC publishes outbox rows to order.events.

### Status push over SSE

**Decision:** Stateful SSE nodes each receive the SAME order.events (own consumer group per node) and filter by orderId before pushing the status to the client.

### Status via long polling

**Decision:** API nodes hold GET /orders/{id}/events for &lt; 30s and subscribe to a Redis Pub/Sub channel; an Events publisher consumes order.events and publishes to order:{id}.

## Related fundamentals

- [Real-time updates](../patterns/real-time-updates.md) · Patterns
- [Multi-step processes (the Saga pattern)](../patterns/multi-step-processes.md) · Patterns
- [Queues and Kafka](../fundamentals/queues-and-kafka.md) · Fundamentals
- [Proxies and load balancing](../fundamentals/proxies-and-load-balancing.md) · Fundamentals
- [Microservices patterns](../patterns/microservices.md) · Patterns

## Related notes

- [Amazon Kindle payments](../case-studies/kindle-payments.md) · Case study
- [Notification system #1](../case-studies/notification-system-1.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

← [Local Delivery Service](local-delivery-service.md) · [Solutions](README.md) · [Online Auction](online-auction.md) →

<!-- END GENERATED: nav -->
