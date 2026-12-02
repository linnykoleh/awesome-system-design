<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Fundamentals](README.md) › Locking

<!-- END GENERATED: breadcrumb -->

# Locking

> [!NOTE]
> Source: Hello Interview, System Design in a Hurry, core concepts (Locking), text and figure.

- You'll be forced to contend with locks when you consider race conditions. 
- A race condition is a situation where multiple clients are trying to access the same resource at the same time. 
- This can lead to data corruption, lost updates, and other bad things.
- In many cases, we can avoid locking by employing an "optimistic" concurrency control strategy, especially if the work to be done is either read-only or can be retried. 
- In an optimistic strategy we're going to assume that we can do the work without locking and then check to see if we were right. 
- In most systems, we can use a "compare and swap" operation to do this.

![13.png](../images/system.design.8/13.png)

<!-- BEGIN GENERATED: nav -->

---

← [Monitoring and load testing](monitoring-and-load-testing.md) · [Fundamentals](README.md) · [Numbers every programmer should know](latency-numbers.md) →

<!-- END GENERATED: nav -->
