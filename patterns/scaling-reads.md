<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Patterns](README.md) › Scaling reads

<!-- END GENERATED: breadcrumb -->

# Scaling reads

> [!NOTE]
> Source: the outline follows Hello Interview, System Design in a Hurry, "Scaling Reads" pattern.

## Optimize read performance within your database

- Indexing
- Hardware Upgrades
- Denormalization

## Scale your database horizontally

- Read Replicas
- Database Sharding
  - Vertical partitioning (Post, User, Likes)
  - Horizontal partitioning (By records)
  - Geographic sharding
    - Particularly effective for global read scaling. 
    - Store US user data in US databases, European data in European databases. 
    - Users get faster reads from nearby servers while reducing load on any single database.

## Add external caching layers

- Application-Level Caching
  - In-memory caches like Redis or Memcached sit between your application and database.
- CDN and Edge Caching

<!-- BEGIN GENERATED: nav -->

---

← [Multi-step processes (the Saga pattern)](multi-step-processes.md) · [Patterns](README.md) · [Scaling writes](scaling-writes.md) →

<!-- END GENERATED: nav -->
