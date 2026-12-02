<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Patterns](README.md) › Multi-step processes (the Saga pattern)

<!-- END GENERATED: breadcrumb -->

# Multi-step processes (the Saga pattern)

> [!NOTE]
> Source: the text follows Hello Interview, System Design in a Hurry, "Multi-step Processes" pattern; the figures are from ByteByteGo, "Saga Pattern Demystified: Orchestration vs Choreography".

- Saga is a sequence of local steps where each step has a matching compensating action that undoes it.
- You run the steps one at a time, and if a later one fails, you walk backwards firing those compensations to unwind whatever already happened.
- There are two ways to coordinate a saga:
  - `Choreography`
  - `Orchestration`

## Choreography

- There is no coordinator at all
- Each worker subscribes to the events it cares about, does its piece, and emits new events for the next worker to react to.
- Choreography works great for fully independent services and for mid-complexity workflows.

![33.png](../images/system.design.10/33.png)

## Orchestration

- Where a single coordinator owns the flow and tells workers what to do.
- Because the whole sequence lives in one place, orchestration works best for very complex workflows where you need central control and visibility.

![34.png](../images/system.design.10/34.png)

<!-- BEGIN GENERATED: nav -->

---

← [Dealing with Contention](contention.md) · [Patterns](README.md) · [Scaling reads](scaling-reads.md) →

<!-- END GENERATED: nav -->
