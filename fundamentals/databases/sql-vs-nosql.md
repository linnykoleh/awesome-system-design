<!-- BEGIN GENERATED: breadcrumb -->

[Home](../../README.MD) › [Fundamentals](../README.md) › [Databases](README.md) › SQL vs NoSQL

<!-- END GENERATED: breadcrumb -->

# SQL vs NoSQL

> [!NOTE]
> Source: the SQL vs NoSQL cheatsheet is by Satish Chandra Gupta (see the caption under it); the LSM-tree vs B-tree slide is from Mikhail Smarshchok, System Design for Interviews and Beyond; the row-oriented storage sentence quotes Martin Kleppmann, Designing Data-Intensive Applications, ch. 3; the ACID vs BASE graphic is probably from the Neo4j blog, 'ACID vs. BASE Explained'; figure 4.4, the 'store some data' flowchart and the OLTP/OLAP diagram are third-party (origin not identified).

![asidvsbase.webp](../../images/system.design.1/asidvsbase.webp)

![04fig04_alt.jpg](../../images/system.design.1/04fig04_alt.jpg)

![photo_2023-02-15_09-50-11.jpg](../../images/system.design.1/photo_2023-02-15_09-50-11.jpg)

<sub>Source: [SQL vs. NoSQL: Cheatsheet for AWS, Azure, and Google Cloud](https://scgupta.link/datastores) by Satish Chandra Gupta, [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/).</sub>

![simple-map-for-db.png](../../images/system.design.4/simple-map-for-db.png)

## OLTP vs OLAP

![28.png](../../images/system.design.10/28.png)

### OLTP (Online Transaction Processing) databases

`OLTP` — for operational systems: storing and processing transactions in real time (banking, e-commerce orders, ticket booking). For many short transactions. Typical operations:` INSERT INTO orders`, `UPDATE balance`.

- MySQL
- Oracle
- PostgreSQL
- MongoDB

In most `OLTP` databases, storage is laid out in a row-oriented fashion: all the values from one row  of a table are stored next to each other. Document databases are similar: an entire document is typically stored as one contiguous sequence of bytes

### OLAP (Online Analytical Processing) databases

`OLAP` — for analytics: complex queries, aggregations, and analysis of large datasets (BI, reporting, forecasting). For few long-running, heavy queries. Typical operations: `SELECT SUM(sales) GROUP BY region`.

- ClickHouse
- Apache Druid
- Apache Pinot
- Snowflake

Bank data warehouse where analysts calculate regional spending, yearly trends, fraud patterns.

### LSM-tree vs B-tree

![19.png](../../images/system.design.7/19.png)

- `LSM-tree` (log-structured merge-tree) databases use optimizations to speed up reads (bloom filters, internal cache, read-only memtables)
- sharding helps to increase write throughput for both LSM-tree and B-tree databases
- distributed cache in front of an `LSM` or `B-tree` database helps to increase read throughput and reduce latency

<!-- BEGIN GENERATED: nav -->

---

← [Elasticsearch](elasticsearch.md) · [Databases](README.md)

<!-- END GENERATED: nav -->
