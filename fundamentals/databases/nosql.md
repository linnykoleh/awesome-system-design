<!-- BEGIN GENERATED: breadcrumb -->

[Home](../../README.MD) › [Fundamentals](../README.md) › [Databases](README.md) › NoSQL Database

<!-- END GENERATED: breadcrumb -->

# NoSQL Database

> [!NOTE]
> Source: the figures in "Simple key-value store" are from Mikhail Smarshchok, System Design for Interviews and Beyond (course slides).

- `NoSQL database` is a database that stores and provides access to data that does not have a predefined data
  model. NoSQL databases are highly scalable and are designed to handle large amounts of data and high user
  traffic. They are well suited for storing large sets of user data, such as social media profiles, product
  catalogs, and inventory records. NoSQL databases are also well suited for storing large sets of time series data
  such as clickstreams and location tracking data. NoSQL databases are not good at handling complex queries that
  require joins.

- `Advantages of NoSQL Database`:
    - NoSQL is faster for writes but slower to query.
        - `Log-structured merge tree` is much faster for writes since you don't do anything to maintain structure when you add to it
    - NoSQL has sharding and scaling out of the box
    - Shema is easily changeable

- `Disadvantages of NoSQL Database`:
    - NoSQL databases are more limited in the types of efficient queries that can be done
    - They are less suitable for circumstances where strong consistency is required,
    - Cannot have transactions
    - Joins are hard

## BASE

### ACID related to transactions and BASE related to distributed systems

- **Basically Available** - The system guarantees availability.
- **Soft state** - The state of the system may change over time.
- **Eventual consistency** - The system will become consistent over a period of time.
- **Consistency** - The system will become consistent over a period of time.

## Simple key-value store

![10.png](../../images/system.design.7/10.png)

![11.png](../../images/system.design.7/11.png)

<!-- BEGIN GENERATED: nav -->

---

← [SQL Database](sql.md) · [Databases](README.md) · [Cassandra](cassandra.md) →

<!-- END GENERATED: nav -->
