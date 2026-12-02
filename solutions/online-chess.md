<!--
title: Design Online Chess
short: Online Chess
category: messaging
board: online-chess
patterns: WebSockets; stateful authoritative game server; sorted-set ranking (Redis)
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › Online Chess

<!-- END GENERATED: breadcrumb -->

# Design Online Chess

A realtime chess platform where a stateless matchmaking service and workers pair players from a shared Redis pool, and stateful game services own the authoritative game state, push moves over websockets, coordinate through Redis Pub/Sub per game and update player ratings when a game ends.

**Patterns:** API gateway · load balancer · rate limiting · authentication & authorization (JWT/OAuth) · WebSockets · pub/sub · worker pool · atomic claim of queued requests (Redis) · sorted-set ranking (Redis) · stateful authoritative game server

[![Online Chess architecture diagram](../excalidraw/images/online-chess.png)](../excalidraw/images/online-chess.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Fonline-chess.excalidraw) · [Download .excalidraw](../excalidraw/online-chess.excalidraw)

## Functional requirements

- Players should be able to find an opponent through matchmaking and start a game.
- Players should be able to play in realtime.
- Players should be able to view a global leaderboard and see their rank.

## Non-functional requirements

- Low latency on move propagation (&lt;200ms).
- Consistency > availability for game state (pause in case of issues).
- Scale to handle 500k concurrent games (1M connections).

## Core entities

- Player
- Game
- Move
- MatchRequest

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `POST` | `/matchmaking` | Find an opponent through matchmaking and start a game. | Auth: `JWT`<br>Body: `{ timeControl }  // e.g. "blitz-3-2" = 3 min each, +2s per move`<br>Returns: MatchRequest |
| `WS` | `/games/:gameId` | Play in realtime. Client -> Server: sendMove { from, to, moveNumber }. Server -> Client: moveAck { accepted, reason?, whiteTimeMs, blackTimeMs }, opponentMove { from, to, whiteTimeMs, blackTimeMs }, gameEnd { result }. |  |
| `GET` | `/leaderboard?cursor={cursor}&limit={limit}` | View the global leaderboard. | Returns: Player\[\] |
| `GET` | `/players/:playerId/rank` | See a player's rank. | Returns: { rank, rating } |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **Matchmaking** | id · createdAt · playerId · rating · timeControl · status | SQL DB |
| **Game** | id · createdAt · whitePlayerId · blackPlayerId · status | SQL DB |
| **Moves** | id · playerId · fromSquare · toSquare · moveNumber | SQL DB |
| **Player** | id · name · wins · losses · rating | SQL DB |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **User** | Player client; connected to a game service over websocket |  |
| **API Gateway** | Auth, load balancing, rate limiting |  |
| **Matchmaking Service** | Stateless; accepts match requests |  |
| **Workers** | Read pending match requests from Redis, find compatible opponents and atomically claim requests |  |
| **Redis Sorted-Set** | Shared in-memory pool of pending matchmaking requests; also receives rating updates | Redis |
| **Game Service** | Stateful; owns authoritative game state, validates moves, manages the two clocks, computes ELO at game end |  |
| **Redis Pub/Sub** | Channels keyed by gameId between game service instances | Redis |
| **SQL DB** | Stores matchmaking requests, games, moves, players | SQL |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **User** → **API Gateway**
- **API Gateway** → **Matchmaking Service**
- **Matchmaking Service** ↔ **SQL DB**
- **Matchmaking Service** → **Redis Sorted-Set**
- **Matchmaking Service** → **Workers**
- **Workers** → **Redis Sorted-Set**
- **Game Service** ↔ **User**: Websocket
- **Game Service** ↔ **Redis Pub/Sub (gameId)**
- **Game Service** ↔ **SQL DB**
- **Game Service** → **Redis Sorted-Set**: update rating

## Deep dives & trade-offs

### Matchmaking under high concurrency

**Decision:** Pending matchmaking requests live in Redis as a shared, fast in-memory pool; workers continuously read from Redis, search for compatible opponents and atomically claim requests.

**Why:** Every worker sees the same up-to-date set of players, and atomic claims prevent two workers from matching the same player at the same time, keeping matchmaking fast, scalable and safe under high concurrency.

### Authoritative game state

**Decision:** The Game Service owns the authoritative state: it validates incoming moves, manages the two clocks and pushes validated moves to the opponent.

### Rating updates

**Decision:** When a game ends, the Game Service computes the new ELO for both players from the result and each player's rating as of the start of the game, and updates the rating in the Redis sorted set.

### Delivering moves across game service instances

**Decision:** Game service instances exchange messages through Redis Pub/Sub keyed by gameId.

## Related fundamentals

- [Real-time updates](../patterns/real-time-updates.md) · Patterns
- [Dealing with contention](../patterns/contention.md) · Patterns
- [Locking](../fundamentals/locking.md) · Fundamentals
- [SQL databases](../fundamentals/databases/sql.md) · Fundamentals

<!-- BEGIN GENERATED: nav -->

---

← [Messenger](messenger.md) · [Solutions](README.md) · [Dropbox](dropbox.md) →

<!-- END GENERATED: nav -->
