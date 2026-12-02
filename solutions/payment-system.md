<!--
title: Design a Payment System
short: Payment System
category: infrastructure
board: payment-system
patterns: change data capture (CDC); third-party payment integration (webhooks); reconciliation of timed-out transactions
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › Payment System

<!-- END GENERATED: breadcrumb -->

# Design a Payment System

A payment system where merchants create payment intents and submit card transactions through signed requests, transactions go to external card networks over a secure private protocol, state lives in an ACID Postgres database sharded by merchantId, and CDC into Kafka drives audit storage, reconciliation of timed-out transactions and merchant webhooks.

**Patterns:** API gateway · load balancer · rate limiting · authentication & authorization (JWT/OAuth) · sharding / partitioning · change data capture (CDC) · event streaming (Kafka) · third-party payment integration (webhooks) · object storage · request signing (HMAC-SHA256) · IFrame + asymmetric encryption for card data · reconciliation of timed-out transactions · immutable audit log

[![Payment System architecture diagram](../excalidraw/images/payment-system.png)](../excalidraw/images/payment-system.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Fpayment-system.excalidraw) · [Download .excalidraw](../excalidraw/payment-system.excalidraw)

## Functional requirements

- Merchants can make a payment
- Users can pay via credit/debit card
- Merchants can view status updates for a payment

## Non-functional requirements

- Highly secure
- Consistency >> availability (we deal with money; no double charges)
- Strong durability (auditability)
- Scalable to handle 10k TPS

## Estimates

- 10k transactions per second
- Postgres can handle 10k TPS
- Storage: 500 bytes \* 10^4 (req per day) \* 10^5 (sec in day) = 5 \* 10^11 = 0.5TB per day

## Core entities

- Merchant (business)
- PaymentIntent
- Transaction (many transactions to one payment)

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `POST` | `/api/v1/payment-intents` | Merchant makes a payment | Auth: `JWT`<br>Body: `{ amountInCents, currency, description }`<br>Returns: paymentIntentId |
| `POST` | `/api/v1/payment-intents/{paymentIntentId}/transactions` | User pays via credit/debit card | Auth: `JWT`<br>Body: `{ type, cardDetails }` |
| `GET` | `/api/v1/payment-intents/{paymentIntentId}` | Merchant views status updates for a payment | Auth: `JWT`<br>Returns: PaymentIntent |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **PaymentIntent** | id (pk) · merchantId · customerId · status: created · amount · product · description · ... | DB (ACID), Postgres sharded by merchantId |
| **Transaction** | id (pk) · paymentIntentsId · amount · currency · type · status | DB (ACID), Postgres sharded by merchantId |
| **Merchant** | id · ... · apiKey | DB (ACID) |
| **Audit (immutable events)** | eventType · metadata | S3/NoSQL (fed from the Kafka event stream) |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **Customer** | Pays through the merchant client |  |
| **Merchant Client** | Merchant web client embedding an IFrame for card details |  |
| **Merchant Server** | Merchant backend; receives webhooks |  |
| **API Gateway** | Load balancing, auth, rate limiting (drawn as several instances) |  |
| **Payment Intent service** | Creates and serves payment intents (drawn as several instances) |  |
| **Transaction service** | Creates transactions and sends them to the external payment network (drawn as several instances) |  |
| **DB (ACID)** | Stores payment intents, transactions and merchants; changes are captured with CDC | Postgres, sharded by merchantId |
| **Kafka Event Stream** | Event stream fed by CDC, with 7-30 days durability | Kafka |
| **S3/NoSQL** | Stores the audit trail of immutable events | S3 / NoSQL |
| **Reconciliation service** | Processes timed-out transactions against the external payment network and the DB (drawn as several instances) |  |
| **Webhook** | Reads events and the DB and sends webhooks to the merchant server |  |
| **External Payment Network** | Card networks (Visa, MasterCard, etc.) |  |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **Customer** ↔ **Merchant Client**
- **Merchant Client / Merchant Server** ↔ **API Gateway**
- **API Gateway** ↔ **Payment Intent service**
- **API Gateway** ↔ **Transaction service**
- **Payment Intent service** ↔ **DB (ACID)**
- **Transaction service** ↔ **DB (ACID)**
- **Transaction service** ↔ **External Payment Network**: secure private protocol
- **DB (ACID)** ↔ **Kafka Event Stream**: CDC
- **Kafka Event Stream** ↔ **S3/NoSQL**
- **Kafka Event Stream** ↔ **Reconciliation service**: process timeout transactions
- **Reconciliation service** ↔ **DB (ACID)**
- **Reconciliation service** ↔ **External Payment Network**
- **Kafka Event Stream** ↔ **Webhook**
- **Webhook** ↔ **DB (ACID)**
- **Webhook** ↔ **Merchant Server**: send webhook

## Deep dives & trade-offs

### Authenticating merchant requests

**Decision:** Sign the whole request: signature = HMAC-SHA256(private\_key, request).

**Why:** An X-API-KEY: {apiKey} header alone is rejected as easy for hackers.

### Protecting card details

**Decision:** An IFrame on the merchant client plus asymmetric encryption (RSA).

### Database

**Decision:** Postgres (ACID), sharded by merchantId; it can handle 10k TPS; about 0.5TB per day of storage.

### Event stream and audit

**Decision:** Capture DB changes with CDC into a Kafka event stream (7-30 days durability) that feeds S3/NoSQL with immutable audit events, the reconciliation service and webhooks.

### Reconciliation

**Decision:** A reconciliation service processes timed-out transactions by talking to the external payment network and updating the DB.

### Merchant status updates

**Decision:** A webhook service sends status updates to the merchant server; merchants can also GET the payment intent.

## Related fundamentals

- [Security](../fundamentals/security.md) · Fundamentals
- [SQL databases](../fundamentals/databases/sql.md) · Fundamentals
- [Queues and Kafka](../fundamentals/queues-and-kafka.md) · Fundamentals
- [Multi-step processes (the Saga pattern)](../patterns/multi-step-processes.md) · Patterns
- [Proxies and load balancing](../fundamentals/proxies-and-load-balancing.md) · Fundamentals

## Related notes

- [Amazon Kindle payments](../case-studies/kindle-payments.md) · Case study
- [Authentication and authorization system](../case-studies/auth-system.md) · Case study
- [Fraud detection system](../case-studies/fraud-detection.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

← [Job Scheduler](job-scheduler-service.md) · [Solutions](README.md) · [Rate Limiter](rate-limiter.md) →

<!-- END GENERATED: nav -->
