<!-- BEGIN GENERATED: breadcrumb -->

[Home](../../README.MD) › [Fundamentals](../README.md) › [Databases](README.md) › Cassandra

<!-- END GENERATED: breadcrumb -->

# Cassandra

> [!NOTE]
> Source: Hello Interview, Cassandra deep dive (data model text and diagram); DesignGurus, Grokking the Advanced System Design Interview, Cassandra chapter (coordinator, replication, compaction text and figures); Mikhail Smarshchok, System Design for Interviews and Beyond (read path and LSM-tree slides); quotes from DataStax docs and Martin Kleppmann, Designing Data-Intensive Applications, ch. 3. The 'Storage layer' figure is third-party (origin not identified).

- [How are Cassandra transactions different from RDBMS transactions?](https://docs.datastax.com/en/cassandra-oss/2.2/cassandra/dml/dmlTransactionsDiffer.html)
- [Top 23 Cassandra Interview Questions and Answers](https://www.guru99.com/cassandra-interview-questions.html)

> Cassandra supports atomicity and isolation at the row-level, but trades transactional isolation and atomicity for high availability and fast write performance. Cassandra writes are durable.

> Cassandra uses client-side timestamps to determine the most recent update to a column. The latest timestamp always wins when requesting data, so if multiple client sessions update the same columns in a row concurrently, the most recent update is the one seen by readers.

> The idea behind column-oriented storage is simple: don’t store all the values from one row
together, but store all the values from each column together instead. If each column is stored in
a separate file, a query only needs to read and parse those columns that are used in that query,
which can save a lot of work.

## Data model

- `Keyspace` - Keyspaces are basically data containers, and can be likened to "databases" in relational systems like Postgres or MySQL
- `Table` - A table is container for your data, in the form of rows
- `Row` - A row is a container for data. It is represented by a primary key and contains columns.
- `Column` - A column contains data belonging to a row
- `Partition Key` - One or more columns that are used to determine `what partition` the row is in
- `Clustering Key` - Zero or more columns that are used to determine `the sorted order of rows` in a table

![17.png](../../images/system.design.10/17.png)

![20.png](../../images/system.design.8/20.png)

## Partitioner

![18.png](../../images/system.design.10/18.png)

## Coordinator node

- A client may connect to any node in the cluster to initiate a read or write query. 
- This node is known as the coordinator node. 
- The coordinator identifies the nodes responsible for the data that is being written or read and forwards the queries to them.

![19.png](../../images/system.design.10/19.png)

## Replication

- The `replication factor` is the number of nodes that will receive the copy of the same data
- `Replication strategy`:
  - `Simple replication strategy` - This strategy is used only for a single data center cluster
  - `Network topology strategy` - This strategy is used for multiple data-centers. This enables us to specify how many replicas will be placed in each data center.

![21.png](../../images/system.design.10/21.png)

![22.png](../../images/system.design.10/22.png)

## Write

![7.png](../../images/system.design.8/7.png)

1. Write Request → `Commit Log`:
   - The incoming data is first written to the commit log (a disk-based transaction log) to ensure durability.
   - This guarantees that even if the node crashes, the data can be recovered from the commit log.
2. Simultaneously, the data is added to the `Memtable`: 
   - The same data is stored in the `memtable`, which resides in memory. The `memtable` is a temporary in-memory structure where Cassandra writes data for fast access and updates.
3. When the `Memtable` reaches its size threshold: 
   - The memtable is flushed to disk as a new `SSTable` (Sorted Strings Table),
      which is an immutable, disk-based structure.
   - At this point, the associated entries in the commit log for the flushed `memtable` are deleted,
      as the data is now durably stored in the `SSTable` (Sorted String Table).

## Read

![17.png](../../images/system.design.7/17.png)

## LSM-tree (Compaction)

- SSTables are immutable, which helps Cassandra achieve such high write speeds. 
- Flushing of MemTable to SStable is a continuous process. This means we can have a large number of SStables lying on the disk. 
- While reading, it is tedious to scan all these SStables. So, to improve the read performance, we need compaction. 
- `Compaction` in Cassandra refers to the operation of merging multiple related SSTables into a single new one. 
- During compaction, the data in SSTables is merged: the keys are merged, columns are combined, obsolete values are discarded, and a new index is created.
- On compaction, the merged data is sorted, a new index is created over the sorted data, and this freshly merged, sorted, and indexed data is written to a single new SSTable.
- Tombstones are removed as part of compaction
  - A tombstone is similar to the idea of a "soft delete" from the relational database world. When we delete data, Cassandra does not delete it right away, instead associates a tombstone with it, with a time to expiry. 
  - In other words, a tombstone is a marker that is kept to indicate data that has been deleted.
  - Each tombstone has an expiry time associated with it, representing the amount of time that nodes will wait before removing the data permanently. By default, each tombstone has an expiry of `ten days`.

![18.png](../../images/system.design.7/18.png)

<!-- BEGIN GENERATED: nav -->

---

← [NoSQL Database](nosql.md) · [Databases](README.md) · [Elasticsearch](elasticsearch.md) →

<!-- END GENERATED: nav -->
