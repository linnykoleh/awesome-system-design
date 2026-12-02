<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Fundamentals](README.md) › Caching

<!-- END GENERATED: breadcrumb -->

# Caching

> [!NOTE]
> Source: the cache-aside, read/write-through and write-back text is from Umer Mansoor, "Caching Strategies and How to Choose the Right One" (CodeAhoy, 2017); slides from Mikhail Smarshchok, System Design for Interviews and Beyond; infographics by Isha Rani (LinkedIn), Architecture Notes ("Redis Explained") and ByteByteGo; eviction policy descriptions from the Redis redis.conf; the cache stampede note follows Wikipedia. The "Remember" callout and the LRU/LFU graphic are third-party (origin not identified).

## Cache

- `Cache` is a temporary storage area for data that is accessed very frequently. It is used to increase the
  performance of data retrieval operations. It is also used to reduce the load on the database by storing
  frequently accessed data in the cache.
- Types (_It’s a good practice to include a brief point about cache invalidation during system design interviews_):
    - `LRU Cache` - Least Recently Used Cache
    - `LFU Cache` - Least Frequently Used Cache
- Generally, caching is used for read-heavy systems.

![cache.png](../images/system.design.5/cache.png)

![33.png](../images/system.design.6/33.png)

![34.png](../images/system.design.6/34.png)

- https://codeahoy.com/2017/08/11/caching-strategies-and-how-to-choose-the-right-one

### Cache types:

![3.gif](../images/system.design.7/3.gif)

#### Cache-Aside
 
- The cache sits on the side and the application directly talks to both the cache and the database.
  There is no connection between the cache and the primary database. All operations to cache and the database are
  handled by the application. Cache-aside caches are usually general purpose and work best for `read-heavy`
  workloads.
    1. The application first checks the cache.
    2. If the data is found in cache, we’ve cache hit. The data is read and returned to the client.
    3. If the data is not found in cache, we’ve cache miss. The application has to do some extra work. It
       queries the database to read the data, returns it to the client, and stores the data in cache so the
       subsequent reads for the same data results in a cache hit.

![38.png](../images/system.design.6/38.png)

#### Read-Write-Through

- `Read-through cache` sits in-line with the database. When there is a cache miss, it loads
  missing data from database, populates the cache, and returns it to the application. Read-through caches work best
  for `read-heavy` workloads when the same data is requested many times. For example, a news story.
    1. In cache-aside, the application is responsible for fetching data from the database and populating the cache.
       In read-through, this logic is usually supported by the library or stand-alone cache provider.
    2. Unlike cache-aside, the data model in read-through cache cannot be different than that of the database.

- `Write-Through Cache` - data is first written to the cache and then to the database. The cache sits in-line with
  the database and writes always go through the cache to the main database. This helps cache maintain consistency
  with the main database.
    1. The application writes the data directly to the cache.
    2. The cache updates the data in the main database. When the write is complete, both the cache and the database
       have the same value and the cache always remains consistent.

![1.png](../images/system.design.7/1.png)

#### Write-Back

- `Write-Back` or `Write-Behind` - Here, the application writes data to the cache which `stores the data in queue` and
  acknowledges to the application immediately. Then later, the cache writes the data back to the database. Here, the
  application writes data to the cache which stores the data and acknowledges to the application immediately. Then
  later, the cache writes the data back to the database. Write back caches improve the write performance and are
  good for `write-heavy` workloads.

![2.png](../images/system.design.7/2.png)

### Deduplication cache

![3.png](../images/system.design.3/3.png)

![35.png](../images/system.design.6/35.png)

![36.png](../images/system.design.6/36.png)

![37.png](../images/system.design.6/37.png)

### Redis

- In-memory data structure store, used as a database, cache, and message broker
- Redis is single threaded, means operations are `atomic` and there is no race condition 
- Need to think about adding random value to the key to avoid `hot key issue` to evenly distribute the load among the nodes
- Support `TTL` - time to live, when the key is expired, it will be removed from the cache
- Structure:
    - `String` - simple key-value pairs
    - `Hash` - map between string fields and string values
    - `List` - collection of strings, sorted by insertion order
    - `Set` - collection of unique strings
    - `Sorted Set` - collection of unique strings with scores
    - `HyperLogLog` - probabilistic data structure used to estimate the cardinality of a set
    - `Geospatial` - store geospatial data
- Patterns:
     - `Pub/Sub`
     - `Streams`

![15.jpg](../images/system.design.6/15.jpg)

![16.jpg](../images/system.design.6/16.jpg)

- Persistence:
    - `RDB` - snapshot of the dataset in memory at a given point in time, `2x` of memory
    - `AOF` - log only commands that change the dataset, slow restart, because we need to execute all commands

![17.png](../images/system.design.6/17.png)

- Keys Eviction — sometimes you are facing up with the situation, when you trying to put in more keys then system allows (maxmemory limit). Redis can handle this in 6 different ways. This process is controlled by eviction policy. Available modes:
  - `volatile-lru` Evict using approximated LRU among the keys with an expire set.
  - `allkeys-lru` Evict any key using approximated LRU.
  - `volatile-lfu` Evict using approximated LFU among the keys with an expire set.
  - `allkeys-lfu` Evict any key using approximated LFU.
  - `volatile-random` Remove a random key among the ones with an expire set.
  - `allkeys-random` Remove a random key, any key.
  - `volatile-ttl` Remove the key with the nearest expire time (minor TTL)
  - `noeviction` Don't evict anything, just return an error on write operations.
- `LRU` means Least Recently Used LFU means Least Frequently Used

![18.png](../images/system.design.6/18.png)

#### Cache problems

- `Cache stampede` - when a cache is invalidated, and multiple requests try to repopulate the cache at the same time.
  - It can be solved by using random for every request before cache invalidation.
  - https://en.wikipedia.org/wiki/Cache_stampede

<!-- BEGIN GENERATED: nav -->

---

← [Distributed consistency](distributed-consistency.md) · [Fundamentals](README.md) · [Queues and Kafka](queues-and-kafka.md) →

<!-- END GENERATED: nav -->
