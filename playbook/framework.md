<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Interview playbook](README.md) › Interview framework

<!-- END GENERATED: breadcrumb -->

# Interview framework

> [!NOTE]
> Source: the step order and the non-functional requirement prompts follow Hello Interview, System Design in a Hurry: Delivery Framework (text and diagram); the NFR slides and tables are from Mikhail Smarshchok, System Design for Interviews and Beyond; the '10 Mistakes' infographic is by Shalini Goyal (LinkedIn); the availability table is from Alex Xu, System Design Interview - An Insider's Guide, Vol. 1, ch. 2; the deep-dive component list probably follows the topic index of [donnemartin/system-design-primer](https://github.com/donnemartin/system-design-primer) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)).

## System Design requirements

> Do not jump right in to give a solution. Slow down.
> Think deeply and ask questions to clarify requirements and assumptions.
> This is extremely important.

![14.png](../images/system.design.8/14.png)

- `Requirements (3-5 min)`
    - `Functional`
        - Start with the customer and work backwards
        - **Who** will use the system
        - **How** the system will be used
        - Choosing just the `top 3` features 
        - Adding features that are out of scope is a _nice to have_, it shows product thinking
        - Ask your interviewer: _“Are there any important requirements you have in mind that I’ve overlooked?”_
    - `Ask interviewer what the Scale of the system will be`  
        - 1B users
        - 10M dau
        - 100k rps
        - 10k tps
    - `Non functional` (use **why** you used such NFR)
        - **Ask interviewer what the Scale of the system will be** 
        - **CAP Theorem**: Should your system prioritize `consistency` or `availability`? `Partition tolerance` is a given in distributed systems. 
          - Strong consistency
          - Eventual consistency
          - Causal Consistency — correct order of events
        - **Latency**: How quickly does the system need to respond to user requests? Specifically consider any requests that require meaningful computation. For example, low latency search when designing Yelp.
          - Rendering feeds in under 200ms
        - **High availability** system uptime in percentage
          - 99% ⇒ 3.65 days of downtime per year
          - 99.9% ⇒ 8.76 hours of downtime per year
          - 99.99% ⇒ 52 minutes 35 seconds of downtime per year
          - 99.999% ⇒ 5 minutes 15 seconds of downtime per year
          - 99.9999% ⇒ 31 seconds of downtime per year
        - **Scalability**: All systems need to scale, but does this system have unique scaling requirements? For example, does it have bursty traffic at a specific time of day? Are there events, like holidays, that will cause a significant increase in traffic? Also consider the read vs write ratio here. Does your system need to scale reads or writes more?
          - Vertical 
          - Horizontal
          - Elastic — ability to scale up and down
          - Auto-scaling
          - DAU
          - RPS
        - **Durability**: How important is it that the data in your system is not lost? For example, a social network might be able to tolerate some data loss, but a banking system cannot.
          - Backups (full, differential, incremental)
          - RAID
          - Replication
        - **Security**: How secure does the system need to be? Consider data protection, access control, and compliance with regulations.
          - Authentication and Authorization
          - DDOS protection
          - SQL injection
          - Data protection in transit and storage
        - **Fault Tolerance**: How well does the system need to handle failures? Consider redundancy, failover, and recovery mechanisms.
        - **Compliance**: Are there legal or regulatory requirements the system needs to meet? Consider industry standards, data protection laws, and other regulations.
        - **Maintainability**
          - Failure modes and mitigations
          - Monitoring
          - Testing
          - Deployment
        - **Cost**
          - Engineering cost
          - Maintenance cost
          - Resource cost
- `Core entities (2 min)`
  - Example: User, Post, Comment, Like, Event, Ticker, etc.
- `API design (5–7 min)`
  - Putting sensitive information like `userId` in the request body is a security risk, put it in the request headers instead
  - It's ok to have simple APIs from the start that you evolve as your design progresses
  - Public endpoints
    - CRUD
  - Private endpoints
- `High level design (10–15 min)`
  - Start with something simple (_Focus on a relatively simple design that meets the core functional requirements, and then layer on complexity to satisfy the non-functional requirements in your deep dives section_)
      - Single service solution
      - Design monolith service and then break it into microservices
   - APIs for Read/Write scenarios for crucial components
   - Simple `database schema` next to the database components, according to the **core entities**
   - High level design for a Read/Write scenario
     - High level design for `Read heavy` scenario
     - High level design for `Write heavy` scenario
- `Deep dives (15-20 min)`
    - Scaling the high-level design
    - Scaling individual components:
        - Availability, Consistency, and Scale story for each component
        - Consistency and availability patterns
    - Think about the following components, how they would fit in, and how it would help:
        - Client (Mobile, Browser)
        - DNS
        - CDN (Push vs Pull)
        - Load Balancers (Active-Passive, Active-Active, Layer 4, Layer 7)
        - Reverse Proxy
        - Blob Storage
        - Application layer scaling (Microservices, Service Discovery, N tier)
        - Database:
          - **SQL**
            - Replication, Sharding, Indexing, Denormalization, SQL Tuning
          - **NoSQL**
            - Types: Key-Value, Wide-Column, Graph, Document, Geospatial, Vector, Full-Text scanning
            - Read heavy: MongoDB, Couchbase
            - Write heavy: Cassandra, ScyllaDB
          - Cold/Hot storage
        - Cache:
            - Client caching, CDN caching, Webserver caching, Database caching, Application caching
            - Eviction policies:
              - LRU, LFU
            - Types: 
              - Cache aside, Write through, Write behind
        - Queue:
          - Message queues
          - Task queues
          - Back pressure
        - Communication:
          - HTTP/S, TCP, UDP, RPC, Web Sockets
    - Logging, Metrics and Automation
- `Estimations (3–5 min)` (_ask interviewer if needed_)
    - Latency/Throughput expectations
    - QPS (Queries Per Second) Read/Write ratio
    - Total/Daily active users
        - Traffic estimates
            - Write (QPS, Volume of data)
            - Read  (QPS, Volume of data)
        - Storage estimates
        - Memory estimates
            - If we are using a cache, what is the kind of data we want to store in cache
            - How much RAM and how many machines do we need for us to achieve this?
            - Amount of data you want to store in disk/ssd
- `Follow-up (2–3 min)`
    - Bottlenecks
    - Scale
      - 1x → 10x: usually a config change. Bigger box, more replicas, tune the pool.
      - 10x → 100x: structural. Caching layer, read replicas, async processing, queues.
      - 100x → 1000x: topology. Sharding, regional partitioning, CDN, separate write/read systems entirely (CQRS).
      - 1000x+: different system. You probably need to rebuild the hot component on different primitives.
    - Failure Handling
      - Timeouts
      - Retries
        - exponential backoff
        - jitter
      - Circuit Breakers
      - Bulkheads
    - SPOF
    - Latency (use other protocols, cache, multi-threading, faster algorithms, compression, cdn)
    - Security
    - Cost
    - Monitoring


![1.png](../images/system.design.3/1.png)

![2.png](../images/system.design.3/2.png)

![19.png](../images/system.design.6/19.png)

![20.png](../images/system.design.6/20.png)

![numbers_4.png](../images/system.design.1/numbers_4.png)

![29.png](../images/system.design.10/29.png)

<!-- BEGIN GENERATED: nav -->

---

[Interview playbook](README.md) · [Common tradeoffs](tradeoffs.md) →

<!-- END GENERATED: nav -->
