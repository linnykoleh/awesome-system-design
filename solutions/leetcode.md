<!--
title: Design LeetCode
short: LeetCode
category: collaboration
board: leetcode
patterns: sandboxed code execution (containers); message queue; sorted-set leaderboard (Redis)
-->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Solutions](README.md) › LeetCode

<!-- END GENERATED: breadcrumb -->

# Design LeetCode

An online coding judge where users browse problems, submit code that runs in isolated per-language Docker containers fed from a fairness queue, and follow near-realtime competition leaderboards kept in a Redis sorted set.

**Patterns:** API gateway · load balancer · rate limiting · authentication & authorization (JWT/OAuth) · message queue · worker pool · sandboxed code execution (containers) · client polling · sorted-set leaderboard (Redis)

[![LeetCode architecture diagram](../excalidraw/images/leetcode.png)](../excalidraw/images/leetcode.png)

[Open in Excalidraw](https://excalidraw.com/#url=https%3A%2F%2Fraw.githubusercontent.com%2Flinnykoleh%2Fawesome-system-design%2FHEAD%2Fexcalidraw%2Fleetcode.excalidraw) · [Download .excalidraw](../excalidraw/leetcode.excalidraw)

## Functional requirements

- View a list of problems.
- View a given problem & code a solution.
- Submit solution & get feedback.
- Support competitions live leaderboard.

## Non-functional requirements

- Availability >> consistency.
- Security & isolation when running users code.
- Scale to support competitions with 100k users.
- Near realtime leaderboard.

## Estimates

- 100k DAU
- 5M total accounts
- 3k problems
- 100k peak for competitions
- Competition: 90 min, 10 problems, up to 100K users, rank by number of problems solved

## Core entities

- User
- Problem
- Submission
- Competition
- Leaderboard

## API

| Method | Path | Description | Details |
| --- | --- | --- | --- |
| `GET` | `/api/v1/problems?category={}&page_size={}&page_num={}` | View a list of problems. | Auth: `JWT \| userToken \| sessionToken`<br>Returns: Problems\[\] (200) |
| `GET` | `/api/v1/problem/{problemId}` | View a given problem & code a solution. | Auth: `JWT \| userToken \| sessionToken`<br>Returns: Problem (200, 404) |
| `POST` | `/api/v1/submit/{problemId}` | Submit solution & get feedback. | Auth: `JWT \| userToken \| sessionToken`<br>Body: `{ code, language, competitionId }`<br>Returns: Submission (200) |
| `GET` | `/api/v1/leaderboard/{competitionId}?page_size={}&page_num={}` | Competition live leaderboard. | Auth: `JWT \| userToken \| sessionToken`<br>Returns: Leaderboard |
| `GET` | `/api/v1/submission/{submissionId}` | Check submission result (polling every 3s). | Returns: Submission (200, 404) |

## Data model

| Entity | Fields | Storage |
| --- | --- | --- |
| **Problems** | id (pk) · name · description · difficulty · category · codeStubs \[\] · testCases \[\] | Database (SQL/NoSQL) |
| **Submission** | id · testCaseResults · passed · errors · runTime · ... | Database (SQL/NoSQL) |
| **Competition** | id · startTime · endTime · problems | Database (SQL/NoSQL) |
| **User** | id · ... | Database (SQL/NoSQL) |
| **Leaderboard** | key: leaderboard:competitionId · value: Sorted Set (element: userId, rank: score) | Redis (TTL 10s, LRU) |

## Architecture

### Components

| Component | Role | Tech |
| --- | --- | --- |
| **User** | Client |  |
| **API Gateway** | Load balancing, rate limiting, auth |  |
| **Primary server** | Serves problems, submissions and leaderboard; places submissions on the queue |  |
| **Database** | Stores problems, submissions, competitions, users | SQL/NoSQL |
| **Cache for leaderboard** | Competition leaderboard as a sorted set | Redis (TTL 10s, LRU, single threaded) |
| **Queue** | Holds submissions to run; used for fairness |  |
| **Workers** | Take submissions from the queue, run them in containers and save the result |  |
| **Docker containers** | Fully isolated environment to run code, with Java, Python and JavaScript runtimes | Docker |

### Flows

<sub>→ one way · ↔ both ways</sub>

- **User** ↔ **API Gateway**
- **API Gateway** ↔ **Primary server**: get problems, get problem, submit, leaderboard
- **API Gateway** ↔ **Primary server**: get submission (polling every 3s)
- **Primary server** ↔ **Database**
- **Primary server** ↔ **Cache for leaderboard**: leaderboard
- **Primary server** → **Queue**: place to queue; submit and run code in isolated environment
- **Queue** → **Workers**
- **Workers** → **Docker containers (Java / Python / JavaScript runtimes)**
- **Workers** ↔ **Database**: save submission result

## Deep dives & trade-offs

### Running user code in an isolated environment

**Decision:** Docker containers with a runtime per language (Java, Python, JavaScript); options considered: VM machines, Docker containers, AWS lambdas.

**Why:** Containers give a fully isolated environment to run code; the diagram does not compare the three options.

### Security of code execution

**Decision:** Explicit timeout per execution, CPU & memory bound, read only filesystem, network isolation, no system call.

### Submission queue

**Decision:** Submissions go through a queue before the workers.

### Live leaderboard

**Decision:** Redis sorted set per competition (key leaderboard:competitionId, element userId, score as rank) with TTL 10s and LRU.

### Getting submission results

**Decision:** Client polls the submission endpoint every 3s.

## Related fundamentals

- [Queues and Kafka](../fundamentals/queues-and-kafka.md) · Fundamentals
- [Caching](../fundamentals/caching.md) · Fundamentals
- [Security](../fundamentals/security.md) · Fundamentals
- [Proxies and load balancing](../fundamentals/proxies-and-load-balancing.md) · Fundamentals
- [Long-running tasks](../patterns/long-running-tasks.md) · Patterns
- [Real-time updates](../patterns/real-time-updates.md) · Patterns

## Related notes

- [Online judge for coding contests](../case-studies/online-judge.md) · Case study

<!-- BEGIN GENERATED: nav -->

---

← [Google Docs](google-docs.md) · [Solutions](README.md) · [Miro](miro.md) →

<!-- END GENERATED: nav -->
