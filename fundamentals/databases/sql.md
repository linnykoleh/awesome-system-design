<!-- BEGIN GENERATED: breadcrumb -->

[Home](../../README.MD) › [Fundamentals](../README.md) › [Databases](README.md) › SQL Database

<!-- END GENERATED: breadcrumb -->

# SQL Database

> [!NOTE]
> Source: the relational database definition is from Oracle; the architecture figure, InnoDB locking and redo-log flush settings are from the MySQL Reference Manual; the ACID, lock and EXPLAIN text follows High Performance MySQL (Schwartz, Zaitsev, Tkachenko); the indexing trade-off quote is from Kleppmann, Designing Data-Intensive Applications, ch. 3; the master/slave text and Figure 1-5 are from Alex Xu, System Design Interview - An Insider's Guide, Vol. 1, ch. 1; the view definition is from W3Schools; the ACID infographic is from ByteByteGo; the B-tree, batching, page-cache and zero-copy slides are from Mikhail Smarshchok, System Design for Interviews and Beyond; the index flowchart and specialized-index notes follow Hello Interview; the hash-sharding figure is from DigitalOcean; the lock and replication slides and the InnoDB isolation notes probably come from the Projector Highload Software Architecture course; other replication diagrams are probably from DesignGurus, NeetCode and ByteByteGo; the remaining third-party images and text are not identified.

![mysql-architecture.png](../../images/system.design.6/mysql-architecture.png)

- `Relational database` is a database that stores and provides access to data points that are related to one another.
  Relational databases are based on the relational model, an intuitive, straightforward way of representing data in
  tables. Each row in the table is a record with a unique ID called the key. The columns of the table hold attributes
  of the data, and each record usually has a value for each attribute, making it easy to establish the relationships
  among data points.
- `Advantages of SQL Databases`:
  - SQL offers more powerful querying out of the box
  - SQL has stronger ACID guarantees out of the box
- `Disadvantages of SQL Databases`:
  - B-Trees, used in SQL DBs, are slower to write into
  - Strong consistency is expensive to reduce latency for
  - SQL does *not* work well for mixed schema data
  - SQL databases are hard to scale horizontally
- `Common problems`:
  - Writing to HDD is slow
  - No indexes for fast reading
  - No enough RAM for caching 
  - Slow writing because of not correct indexes
  - Full scan of the table
  - Locking in transactions

## ACID

- **Atomicity** 
  - The transaction must function as a single, indivisible unit of work such that the entire transaction is either committed or cancelled. 
  - When transactions are atomic, there is no such thing as a partially completed transaction: all or nothing.
- **Consistency** 
  - The database must always transition from one consistent state to another.
- **Isolation**
  - The results of a transaction are `usually` invisible to other transactions until it is completed.
  - This occurs because changes made by a transaction are directly written to the database and are visible to other transactions `without using snapshots`.
- **Durability** 
  - Once committed, the changes made during the transaction become permanent. 
  - This means that changes must be recorded so that data cannot be lost in the event of a system failure.

![14.gif](../../images/system.design.6/14.gif)

### !!! ACID relates to transactions

## Explain

- The `EXPLAIN` command is the primary way to find out what decisions the query optimizer is making. It has a lot of limitations and doesn't always tell the truth, but since there's no better one anyway, it makes sense to learn how to use it so you can make educated guesses about how queries are executed.
- Explain vs Explain Analyze 
  - `Explain` - just gives you the query plan, but doesn't actually run the query
  - `Explain Analyze` - actually **runs** the query and gives you the actual time it took to run the query (`turn off the cache` to get the real time)

![9.png](../../images/system.design.6/9.png)

![10.png](../../images/system.design.6/10.png)

- With index, we are using `B-Tree` type of data structure 
  - Because of that, we have `O(log(n))` complexity for searching, inserting, deleting. 
- If we have a lot of indexes, it can slow down the writing because we need to update all indexes
- If we are using `WHERE` in the query we need to check if we have an index for that column, this can improve the
  performance of the query (`O(log(n))` complexity)
- Index can be not used if the query contains a big range of data or when using `functions` for the column

## Views

- `view`
    - virtual table based on the result-set of an SQL statement.
    - A view contains rows and columns, just like a real table.
    - The fields in the view are fields from one or more real tables in the database.
    - `reactively` updated when the data in the base tables changes
    - cannot have indexes
- `materialized view`
    - a database object that contains the results of a query.
    - this is a snapshot of the data, and it is not updated automatically when the base table is updated.
    - can have indexes

## Transactions, Isolations, Locks

- Links:
  - https://dev.mysql.com/doc/refman/8.4/en/innodb-enabling-monitors.html
  - https://dev.mysql.com/doc/refman/8.4/en/innodb-standard-monitor.html
- `Read locks` on a resource are `shared` or mutually non-blocking: any number of clients can read from a resource at the same time without affecting each other.
- `Write locks`, on the other hand, are `exclusive`. They exclude the possibility of setting a read lock and other write locks, since the only safe policy is to have only one client writing at a time and prevent all reads of the resource's content for the duration of the write.
  - Always working with `indexes` not with snapshots.
- Different systems have different concurrent access management strategies.
  - `InnoDb` system is great for concurrent access, it has locking on `row` and `table` level
- How to search locks:
  - Execute `SET autocommit=0;` disable auto commit after each request
  - Execute `SET GLOBAL innodb_status_output=ON;` enable InnoDB standard Monitor
  - Execute `SET GLOBAL innodb_status_output_locks=ON;` enable Locks Monitor
  - Execute `SHOW ENGINE INNODB STATUS` - to see the transaction, locks
  - Look for `Transaction` section

![11.png](../../images/system.design.6/11.png)

- `Сonsistent Read`
  - At the time of the first request in a transaction, a `snapshot` of the database data (read view) is created, which `is not affected by changes in parallel transactions`, but is affected by changes in the current one
  - Reading from such a snapshot is called a `non-blocking consistent read`.
    - non-blocking - because no locks are required to create a snapshot
    - consistent — because no operations in the outside world (except DROP TABLE and ALTER TABLE) will affect the snapshot.
  - InnoDB can be asked to take a snapshot before the first request in a transaction, for this you need to mention this at the time of the start of the transaction - `START TRANSACTION WITH CONSISTENT SNAPSHOT`.
  - For 10 parallel transactions, 10 snapshots will be created, and each transaction will work with its own snapshot.

## Types of Locks

- **Shared lock** `(S)` - shared lock, allows other transactions to read the row and set the same shared lock on it, but does not allow changing the row or setting an exclusive lock
  - `SELECT ... LOCK IN SHARE MODE` - Locks affected rows for writing. Other sessions can read, but wait for the end of the transaction to modify the affected rows
- **Exclusive lock** `(X)` - exclusive lock, prohibits other transactions from locking the row, and can also lock the row for both writing and reading, depending on the current isolation level
  - `SELECT... FOR UPDATE` - locks read rows for reading.
- **Intention Locks** - locks on locks. `table-level locks` and only block other locks and operations on the entire table of type LOCK TABLE
  - Types:
    - **Intention shared lock** `(IS)` - blocks only the creation of other shared locks and LOCK TABLE operations. Ex: `SELECT ... LOCK IN SHARE MODE`
    - **Intention exclusive lock** `(IX)` - blocks only the creation of other exclusive locks and LOCK TABLE operations. Ex: `SELECT ... FOR UPDATE`
  - Intentions Locks Protocol
    - Before a transaction can acquire a `shared lock` on a row in a table, it must first acquire an `IS lock` or stronger on the table.    
    - Before a transaction can acquire an `exclusive lock` on a row in a table, it must first acquire an `IX lock` on the table.
- **Gap Locks**
  - Gap lock is needed in order `to avoid the appearance of phantom records`, when, for example, between two identical readings of a range, a neighboring transaction manages to insert a record into this range.
  - A gap lock is a lock between index records, or a gap lock before the first or after the last entry in the index. 
  - For example, `SELECT c1 FROM t WHERE c1 BETWEEN 10 and 20 FOR UPDATE;` prevents other transactions from inserting the value 15 into column t.c1, regardless of whether any such value was already in the column, because gaps between all existing values in the range are locked

![12.png](../../images/system.design.6/12.png)

### Isolation levels

- InnoDB allows you to set the isolation level globally and per session.
  - `SET GLOBAL TRANSACTION ISOLATION LEVEL`
  - `SET SESSION TRANSACTION ISOLATION LEVEL`
- **Levels**:
  - `Read Uncommitted`:
    - All SELECT queries are read in a `non-blocking manner`.
    - Not snapshots at all, reads and writes to the database.
    - Changes to an incomplete transaction can be read in other transactions, and these changes can also be rolled back later.
    - This is the so-called `dirty read`
  - `Read Committed`:
    - Each consistent read, even within the same transaction, sets and reads its own `snapshot`.
    - Within the same transaction, for every `SELECT`, the snapshot is created anew, and works with it.
    - Example:
        - Start Transaction
        - Select 1 — Creating snapshot 1
        - Insert or Update index (snapshots are for reading only)
        - Select 2 — Creating snapshot 2, and we can see the changes from previous insert or update
        - Commit transaction
  - `Repeatable Read`:
    - **Default** isolation level in InnoDB.
    - A `consistent read` (`SELECT`) doesn't block anything, it reads rows `from a snapshot` that is created **on the first read in a transaction**. 
      - The same queries will always return the same result.
    - For `blocking reads` (`SELECT ... FOR UPDATE/LOCK IN SHARE MODE`), UPDATE and DELETE, the lock will depend on the condition type. 
      - If the condition is unique (`WHERE id = 42`), then only the found record `in the index` is locked (record lock). 
      - If the condition is with a range (`WHERE id > 42`), then the `entire range is blocked in the index` (gap lock or next-key lock).
    - Example:
      - Start Transaction 
      - Select 1 — Creating snapshot 1
      - Insert or Update index (snapshots are for reading only)
      - Select 2 — Using snapshot 1
      - Commit transaction
  - `Serializable`:
    - Completely similar to `REPEATABLE READ`, except for one moment. 
    - If autocommit is disabled (and it is disabled when a transaction is explicitly started), then all simple SELECT queries are implicitly converted into `SELECT ... LOCK IN SHARE MODE`, if enabled, each SELECT goes into a separate transaction. 
    - It is used, as a rule, to turn all read requests into `SELECT ... LOCK IN SHARE MODE`, if this cannot be done in the application code.
    - If after select request is insert request, this insert request will wait when the select is finished.
    - This level quarantees that the data will be the same, all requests will be done `in the same order`.
    - Read is possible.
- Considerations
  - `Performance vs Consistency`: 
    - Higher isolation levels like Serializable provide more consistency but at the cost of performance and scalability. 
    - They increase the likelihood of transaction conflicts and can lead to higher rates of transaction rollbacks in high-concurrency environments.
  - `Database Specifics`:
    - Different databases implement these isolation levels in different ways
  - `Deadlocks and Concurrency`: 
    - Higher isolation levels can increase the risk of deadlocks, which your application must handle
  - `Default Settings`: 
    - Be aware of your database's default transaction isolation level and how it affects your application.

## Replication

![13.png](../../images/system.design.10/11.png)


- Some key terms to understand for `replication`:
    - `Replica`: Copy of data
    - `Leader`: Machine that handles write requests to the data store.
    - `Followers`: Machines that are replicas of the leader node, and cater to read requests.
- `Replication` is the process of copying data from one database to another. Replication is used to increase
  availability and reliability of data. It is also used to distribute data geographically so that it can be
  accessed locally from various places.
- Replication fixes the problem of `slow reading`.

![13.png](../../images/system.design.6/13.png)

- A `master database` generally only supports `write` operations. A `slave database` gets copies of
  the data from the master database and only supports read operations. All the data-modifying
  commands like insert, delete, or update must be sent to the master database. Most
  applications require a much higher ratio of reads to writes; thus, the number of slave
  databases in a system is usually larger than the number of master databases.

![replication_3.png](../../images/system.design.1/replication_3.png)

![leader leader replication.png](../../images/system.design.4/leader_leader_replication.png)

### Replication strategies

- **Master-slave replication** - In this strategy, all writes are done to the master database, and the slave
  databases are updated with the changes. If the master database goes down, one of the slave databases can be
  promoted to be the new master. This strategy is simple and easy to implement, but it does not scale well.
    - Example how-to setup master-slave replication: https://github.com/linnykoleh/mysql-replication-demo

  ![replication.png](../../images/system.design.1/replication.png)

- **Master-master replication** - In this strategy, both master databases are writable and both read from the
  slave databases. This strategy can scale well, but it is more complex to implement and it can lead to conflicts
  when the same data is modified concurrently on both master databases.
    - When happened network partitioning with concurrent access, can be a problem with the `data consistency` with this type of replication. This leads to the `hand fixing` of the database.

  ![replication_2.png](../../images/system.design.1/replication_2.png)

## Sharding

- Links:
  - https://www.notion.so/blog/sharding-postgres-at-notion
  - https://onesignal.com/blog/lessons-learned-from-5-years-of-scaling-postgresql

![sharding.png](../../images/system.design.4/sharding.png)

- `Sharding` is a scaling technique, when we split our database into smaller parts. Sometimes these parts can be stored on  several servers. We use this technique when trying to solve problem of slow writing or slow reading. 
  - Sharding helps to fix a problem with `slow writing`(after write, we need to update indexes) 
  - When we have sharding, `master-slave replication` is not needed, because they both are fixing the problem of `slow writing`.
- There are two different kinds of sharding: 
  - `vertical sharding` (also known as partitioning)
  - `horizontal sharding`

![DB_image_2_cropped.png](../../images/system.design.1/DB_image_2_cropped.png)

![DB-Shard-Pic-1-e1513014455288.png](../../images/system.design.1/DB-Shard-Pic-1-e1513014455288.png)

### Sharding strategies

- **Hash-based sharding** - Hash-based sharding is the most common sharding strategy. In this strategy, each
  shard is responsible for a range of the hash values. For example, if we have three shards, one shard may be
  responsible for hash values 0-33, the second shard may be responsible for hash values 34-66, and the third shard
  may be responsible for hash values 67-99. When a new record is inserted into the database, the hash value of the
  key is computed, and the record is inserted into the shard that is responsible for that hash value range.
- **Range-based sharding** - Range-based sharding is similar to hash-based sharding, except that the shards are
  responsible for a range of the actual values of the keys. For example, if we have three shards, one shard may
  be responsible for keys a-m, the second shard may be responsible for keys n-z, and the third shard may be
  responsible for keys 0-9. When a new record is inserted into the database, the key is compared against the
  ranges, and the record is inserted into the shard that is responsible for that key range.
- **List sharding** - List sharding is similar to range-based sharding, except that the shards are responsible
  for a list of the actual values of the keys. For example, if we have three shards, one shard may be responsible
  for keys a, d, g, j, m, p, s, v, y, and the second shard may be responsible for keys b, e, h, k, n, q, t, w, z,
  and the third shard may be responsible for keys c, f, i, l, o, r, u, x. When a new record is inserted into the
  database, the key is compared against the lists, and the record is inserted into the shard that is responsible
  for that key.
- **Directory sharding** - Directory sharding is similar to list sharding, except that the shards are
  responsible for a directory of the actual values of the keys. For example, if we have three shards, one shard
  may be responsible for keys starting with a-m, the second shard may be responsible for keys starting with n-z,
  and the third shard may be responsible for keys starting with 0-9. When a new record is inserted into the
  database, the key is compared against the directories, and the record is inserted into the shard that is
  responsible for that key.

## Indexing

![35.png](../../images/system.design.10/35.png)

- For every write, indexes need to be updated. This can slow down the write operation.
  - This is an important trade-off in storage systems: well-chosen indexes speed up read queries, but every index slows down writes. For this reason, databases don’t usually index everything by default,
    but require you—the application developer or database administrator—to choose indexes manually, using your knowledge of the application’s typical query patterns. You can then choose the
    indexes that give your application the greatest benefit, without introducing more overhead than necessary.
- If a lot of `reads` and not many writes, indexes has to be everywhere.
- If a lot of `writes` then wrap this operation in chunk and write in one transaction to update indexes only once. 
  - Or use sharding to reduce the number of indexes that need to be updated.
- Index can be hash or tree based. Hash is faster but tree is more flexible.

### B-tree

- `B-trees` are self-adjusting trees that can achieve multilevel indexing. They are a generalized form of Binary Search Trees. The data is stored in sorted order in the B-trees. B-tree achieves the efficient utilization of space in nodes, along with keeping the height of the tree small.
- `B+ trees` are an extension of B-trees. The major differences in the data structure are:
  - Only the leaf nodes store the record or reference to the record.
  - All the leaf nodes are connected to form a linked list. This enables sequential access along with direct access.
- Adaptive Hash Index — https://dev.mysql.com/doc/refman/8.4/en/innodb-adaptive-hash.html
  - Even when you have a hash index, you still have a B-tree index.  

![12.png](../../images/system.design.7/12.png)

![13.png](../../images/system.design.7/13.png)

### When to create indexes

- Indexes should be created as soon as slow queries are detected. The slow log in MySQL can help with this.
- Queries that take more than 1 second to execute are the first candidates for optimization.
- Start creating indexes with the most frequent queries.
- A query that takes a second to execute 1000 times a day does more damage than a 10-second query that is executed several times a day.
- Do not create indexes on tables with fewer than a few thousand records. For such sizes, the benefit from using an index will be almost imperceptible.
- Do not create indexes in advance, for example, in a development environment. Indexes should be installed exclusively for the shape and type of workload of the running system.
- Remove unused indexes.

### Specialized Indexes

- In addition to the basic indexing strategies, there are many specialized indexes that are used to solve specific problems. 
- `Geospatial indexes` are used to index location data. This is useful for systems that need to do things like find the nearest restaurant or the nearest gas station. 
- `Vector databases` are used to index high-dimensional data. This is useful for systems that need to do things like find similar images or similar documents. 
- `Full-text indexes` are used to index text data. This is useful for systems that need to do things like search for documents or search for tweets.

## Optimization

### Common ideas for optimization

- Saving data in one transaction by `chunks`, this will reduce the time of rebuilding the indexes. This is possible because of the `atomicity` of the transaction.
- Scan database with https://github.com/major/MySQLTuner-perl
- Use indexes if not used
- Use `show full processlist` to see hosts connected to the database and queries they are running
- Set connection timeout to avoid the situation when the connection is not closed and the database is overloaded
- Use optimize tables - `OPTIMIZE TABLE foo;` - this is a process of defragmenting the space on disc

### Using RAM more than HDD

- For `InnoDB` set buffer size `innodb_buffer_pool_size`
    - https://dev.mysql.com/doc/refman/8.4/en/innodb-buffer-pool-resize.html
    - https://dev.mysql.com/doc/refman/8.4/en/innodb-buffer-pool.html
    - `show variables like '%innodb_buffer_pool_size%';`
    - `SET GLOBAL innodb_buffer_pool_size=402653184;`
- The `InnoDB` buffer uses for:
    - indexes
    - cache
    - temporary tables

### Increase the size of your `redo log` files

- It’s a special log that stores all changes made to the database before they are permanently written to disk
- If the server unexpectedly shuts down, any changes that were made but not yet saved to the main database can be recovered from the redo log.
- Instead of writing each operation directly to the main database, MySQL first writes changes to the redo log
- During a MySQL restart, the redo log is used to recover any changes that were planned but hadn’t yet been written to the main database.
- Small redo log files cause many unnecessary disk writes.
    - `innodb_log_file_size = 512M`

### Define how frequently the data in the `redo log` is flushed to disk during transaction commits

- Use `innodb_flush_log_at_trx_commit` parameter
    - This parameter in MySQL controls how frequently the data in the `redo log` is flushed to disk during transaction commits.
- `0` - writes to the log and flushes to disk once per second, but does nothing for each commit
- `1` - writes to the log and flushes the log to disk every transaction. Default value
- `2` - writes to the log every commit, flushes to disk once a second

### Use batching for reducing I/O operations

![20.png](../../images/system.design.7/20.png)

### Use zero-copy read (avoid page-cache)

![21.png](../../images/system.design.7/21.png)

![22.png](../../images/system.design.7/22.png)

![23.png](../../images/system.design.7/23.png)

<!-- BEGIN GENERATED: nav -->

---

[Databases](README.md) · [NoSQL Database](nosql.md) →

<!-- END GENERATED: nav -->
