[Home](README.MD) › Credits

# Credits

Many pages in this repository are study notes built on books, courses, videos and articles. This page names every third-party source that has been identified and the pages that use it. Each of those pages also starts with a **Source** note that says which parts are borrowed.

> [!IMPORTANT]
> Except where otherwise noted, the content of this repository is licensed under [CC BY 4.0](LICENSE). Third-party text and figures listed here belong to their authors and are not covered by that license; where a source has its own license (for example CC BY-SA, CC BY-NC-ND or MIT), that license applies to the borrowed part.

## Books

| Source | Used on |
| --- | --- |
| Alex Xu, *System Design Interview – An Insider's Guide*, Vol. 1 | [Numbers every programmer should know](fundamentals/latency-numbers.md) (ch. 2) · [Interview framework](playbook/framework.md) (ch. 2, availability table) · [SQL Database](fundamentals/databases/sql.md) (ch. 1) · [Distributed consistency](fundamentals/distributed-consistency.md) (ch. 6, CAP example) · [Design Rate Limiter #2](case-studies/rate-limiter-2.md) (ch. 4) · [Design Consistent hashing](case-studies/consistent-hashing.md) (ch. 5) · [Design a key-value store](case-studies/key-value-store.md) (ch. 6) · [Design a unique ID generator in distributed systems](case-studies/unique-id-generator.md) (ch. 7) · [Design a URL shortening service like TinyURL](case-studies/url-shortener.md) (ch. 8) · [Design a web crawler](case-studies/web-crawler.md) (ch. 9) · [Design a notification system #2](case-studies/notification-system-2.md) (ch. 10) · [Design a news feed system](case-studies/news-feed.md) (ch. 11) · [Design a chat system](case-studies/chat-system.md) (ch. 12) · [Design a search autocomplete system](case-studies/search-autocomplete.md) (ch. 13) · [Design video sharing service](case-studies/video-sharing.md) (ch. 14) · [Design a google drive](case-studies/google-drive.md) (ch. 15) |
| Alex Xu, Sahn Lam, *System Design Interview – An Insider's Guide*, Vol. 2, ch. 9 "S3-like Object Storage" | [Design an Amazon S3 or Object Storage](case-studies/object-storage.md) (through a video that follows the chapter) |
| Martin Kleppmann, *Designing Data-Intensive Applications*, ch. 3 | [SQL Database](fundamentals/databases/sql.md) · [Cassandra](fundamentals/databases/cassandra.md) · [SQL vs NoSQL](fundamentals/databases/sql-vs-nosql.md) |
| Baron Schwartz, Peter Zaitsev, Vadim Tkachenko, *High Performance MySQL* | [SQL Database](fundamentals/databases/sql.md) |
| Neha Narkhede, Gwen Shapira, Todd Palino, *Kafka: The Definitive Guide*, ch. 4 | [Queues and Kafka](fundamentals/queues-and-kafka.md) |

## Courses

| Source | Used on |
| --- | --- |
| [Hello Interview](https://www.hellointerview.com/learn/system-design/in-a-hurry/introduction), *System Design in a Hurry* (delivery framework, core concepts, patterns, deep dives) | [Interview framework](playbook/framework.md) · [Networking](fundamentals/networking.md) · [Proxies and load balancing](fundamentals/proxies-and-load-balancing.md) · [Locking](fundamentals/locking.md) · [Queues and Kafka](fundamentals/queues-and-kafka.md) · [SQL Database](fundamentals/databases/sql.md) · [Cassandra](fundamentals/databases/cassandra.md) · [Elasticsearch](fundamentals/databases/elasticsearch.md) · [Real-time Updates](patterns/real-time-updates.md) · [Dealing with Contention](patterns/contention.md) · [Multi-step processes (the Saga pattern)](patterns/multi-step-processes.md) · [Scaling reads](patterns/scaling-reads.md) · [Scaling writes](patterns/scaling-writes.md) · [Managing Long Running Tasks](patterns/long-running-tasks.md) |
| Hello Interview, problem breakdowns: [Ad Click Aggregator](https://www.hellointerview.com/learn/system-design/problem-breakdowns/ad-click-aggregator) (Evan King), [Distributed Rate Limiter](https://www.hellointerview.com/learn/system-design/problem-breakdowns/distributed-rate-limiter) (including the pasted algorithm figures) | [Design an Ad Click Aggregator](solutions/ad-click-aggregator.md) · [Design a Rate Limiter](solutions/rate-limiter.md) |
| Mikhail Smarshchok, *System Design for Interviews and Beyond* (LeetCode course) | [Interview framework](playbook/framework.md) · [Networking](fundamentals/networking.md) · [CDN](fundamentals/cdn.md) · [Security](fundamentals/security.md) · [Proxies and load balancing](fundamentals/proxies-and-load-balancing.md) · [Caching](fundamentals/caching.md) · [Queues and Kafka](fundamentals/queues-and-kafka.md) · [Reliability](fundamentals/reliability.md) · [Monitoring and load testing](fundamentals/monitoring-and-load-testing.md) · [SQL Database](fundamentals/databases/sql.md) · [NoSQL Database](fundamentals/databases/nosql.md) · [Cassandra](fundamentals/databases/cassandra.md) · [SQL vs NoSQL](fundamentals/databases/sql-vs-nosql.md) · [Design a system to count videos views](case-studies/video-view-counter.md) (gossip protocol) · [Fraud detection system](case-studies/fraud-detection.md) · [Authentication and authorization system](case-studies/auth-system.md) · [Monitoring system](case-studies/monitoring-system.md) |
| DesignGurus, *Grokking the System Design Interview* | [Proxies and load balancing](fundamentals/proxies-and-load-balancing.md) · [SQL Database](fundamentals/databases/sql.md) (probably, replication diagram) · [Design a Dropbox](case-studies/dropbox.md) (through a video that follows the course) |
| DesignGurus, *Grokking the Advanced System Design Interview*, Cassandra chapter | [Cassandra](fundamentals/databases/cassandra.md) |
| DesignGurus, *Grokking Microservices Design Patterns* | [Microservices design patterns](patterns/microservices.md) |
| NeetCode, system design course | [SQL Database](fundamentals/databases/sql.md) (probably, replication sketches) |
| Projector, *Highload Software Architecture* | [High-load architecture](patterns/high-load-architecture.md) (probably) · [SQL Database](fundamentals/databases/sql.md) (probably) · [Monitoring and load testing](fundamentals/monitoring-and-load-testing.md) (probably) |

## Videos

| Source | Used on |
| --- | --- |
| Mikhail Smarshchok, *System Design Interview* video lectures (YouTube) | [Design Rate Limiter #1](case-studies/rate-limiter-1.md) · [Design a notification system #1](case-studies/notification-system-1.md) · [Distributed Message Queue](case-studies/distributed-message-queue.md) · [Design a distributed cache system](case-studies/distributed-cache.md) · [Top K Problem #2](case-studies/top-k.md) · [Design a system to count videos views](case-studies/video-view-counter.md) |
| Exponent, system design mock interviews | [Design TikTok](case-studies/tiktok.md) · [Design Reddit home page feed](case-studies/reddit-feed.md) · [Design Parking Garage](case-studies/parking-garage.md) · [Design Facebook Messenger](case-studies/facebook-messenger.md) · [Design Instagram](case-studies/instagram.md) · [Design Amazon Kindle Payments](case-studies/kindle-payments.md) |
| Gaurav Sen, "How to avoid cascading failures in a distributed system" (YouTube) | [Reliability](fundamentals/reliability.md) |
| Gaurav Sen (InterviewReady), video on the NoSQL write path (YouTube) | [Design a key-value store](case-studies/key-value-store.md) |
| Aleksandr Barmin, "System Design Interview – Designing Google Docs" (YouTube) | [Designing Google Docs](case-studies/google-docs.md) |
| ByteByteGo, video on multi-leader replication (frame) | [SQL Database](fundamentals/databases/sql.md) (probably) |

## Articles and blogs

| Source | Used on |
| --- | --- |
| ByteByteGo blog and newsletter | [REST API example](fundamentals/rest-api.md) ("Design Effective & Safe APIs") · [Multi-step processes (the Saga pattern)](patterns/multi-step-processes.md) ("Saga Pattern Demystified") |
| Martin Fowler, "What do you mean by Event-Driven?" | [High-load architecture](patterns/high-load-architecture.md) (probably) |
| Umer Mansoor, "Caching Strategies and How to Choose the Right One" (CodeAhoy, 2017) | [Caching](fundamentals/caching.md) |
| Architecture Notes (Mahdi Yusuf), "Redis Explained" | [Caching](fundamentals/caching.md) |
| Neo Kim, systemdesign.one, Bloom filter article | [Bloom filter](fundamentals/bloom-filter.md) |
| Cloudflare blog, "How we built rate limiting capable of scaling to millions of domains" | [Design Rate Limiter #2](case-studies/rate-limiter-2.md) |
| Stripe blog, Paul Tarjan, "Scaling your API with rate limiters" | [Design Rate Limiter #2](case-studies/rate-limiter-2.md) |
| [NGINX blog, "Mitigating DDoS Attacks with NGINX and NGINX Plus"](https://blog.nginx.org/blog/mitigating-ddos-attacks-with-nginx-and-nginx-plus) | [DDoS attacks](fundamentals/ddos.md) |
| DigitalOcean, "Understanding Database Sharding" | [SQL Database](fundamentals/databases/sql.md) |
| Neo4j blog, "ACID vs. BASE Explained" | [SQL vs NoSQL](fundamentals/databases/sql-vs-nosql.md) (probably) |
| Prefixy team, "Building Prefixy" | [Design a search autocomplete system](case-studies/search-autocomplete.md) |

## Infographics

| Source | Used on |
| --- | --- |
| Love Sharma, "System Design Blueprint: The Ultimate Guide" (Dev Genius, 2023) | [High-load architecture](patterns/high-load-architecture.md) |
| ByteByteGo infographics ("What does ACID mean?", Redis use cases and persistence) | [SQL Database](fundamentals/databases/sql.md) · [Caching](fundamentals/caching.md) |
| Isha Rani, caching strategies infographic (LinkedIn) | [Caching](fundamentals/caching.md) |
| Shalini Goyal, "10 Mistakes to Avoid in System Design Interviews" (LinkedIn) | [Interview framework](playbook/framework.md) |
| Ibrahim Khalid, network protocols infographic (LinkedIn) | [Networking](fundamentals/networking.md) |
| [Satish Chandra Gupta, "SQL vs. NoSQL: Cheatsheet for AWS, Azure, and Google Cloud"](https://scgupta.link/datastores), [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/) | [SQL vs NoSQL](fundamentals/databases/sql-vs-nosql.md) |
| Microsoft patterns & practices, "Cloud Design Patterns" poster (SSW edition) | [Cloud design patterns](patterns/cloud-design-patterns.md) |

## Wikipedia and Wikimedia Commons

| Source | Used on |
| --- | --- |
| Wikipedia articles ([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)): Single point of failure, Bottleneck (software), Microservices | [High-load architecture](patterns/high-load-architecture.md) |
| Wikipedia, "Consistent hashing" | [Consistent Hashing](fundamentals/consistent-hashing.md) |
| Wikipedia, "CAP theorem" and "PACELC theorem" | [Distributed consistency](fundamentals/distributed-consistency.md) |
| Wikipedia, "Cache stampede" | [Caching](fundamentals/caching.md) |
| Wikipedia, "Bloom filter" | [Bloom filter](fundamentals/bloom-filter.md) |
| Wikipedia, "Slowloris (computer security)" | [DDoS attacks](fundamentals/ddos.md) |
| Wikipedia, "Backup" | [Backups](fundamentals/backups.md) |
| Wikipedia, "Gossip protocol" | [Design a system to count videos views](case-studies/video-view-counter.md) |
| Wikimedia Commons, [Basicot.png](https://commons.wikimedia.org/wiki/File:Basicot.png) by Nusnus, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) | [Operational transformation](fundamentals/operational-transformation.md) |
| Wikimedia Commons, [Perpendicular Recording Diagram.svg](https://commons.wikimedia.org/wiki/File:Perpendicular_Recording_Diagram.svg) by TyIzaeL, public domain | [Storage physics](fundamentals/storage-physics.md) |

## Vendor and project documentation

| Source | Used on |
| --- | --- |
| [donnemartin/system-design-primer](https://github.com/donnemartin/system-design-primer), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [High-load architecture](patterns/high-load-architecture.md) (overview diagram) · [Interview framework](playbook/framework.md) (probably, topic index) |
| Microsoft Azure Architecture Center ("Strangler Fig pattern") and Azure documentation (availability zones) | [Microservices design patterns](patterns/microservices.md) · [Reliability](fundamentals/reliability.md) |
| Chris Richardson, microservices.io, "Pattern: Saga" | [Microservices design patterns](patterns/microservices.md) |
| Oracle, "What is a relational database?", and the MySQL Reference Manual | [SQL Database](fundamentals/databases/sql.md) |
| W3Schools, SQL Views | [SQL Database](fundamentals/databases/sql.md) |
| DataStax documentation (Cassandra) | [Cassandra](fundamentals/databases/cassandra.md) |
| Apache Cassandra documentation, Dynamo architecture | [Design Consistent hashing](case-studies/consistent-hashing.md) |
| Apache Kafka documentation, Introduction | [Queues and Kafka](fundamentals/queues-and-kafka.md) |
| Redis, default `redis.conf` | [Caching](fundamentals/caching.md) |
| Cloudflare Learning Center, "What is edge computing?" | [CDN](fundamentals/cdn.md) |
| Webopedia, CDN definition | [CDN](fundamentals/cdn.md) |
| AWS, Amazon Route 53 documentation | [Networking](fundamentals/networking.md) |
| BuiltWith, web server usage trends | [Networking](fundamentals/networking.md) |
| [laradock](https://github.com/laradock/laradock), Nginx configuration, [MIT License](https://github.com/laradock/laradock/blob/master/LICENSE) | [Networking](fundamentals/networking.md) |
| TechTarget | [Proxies and load balancing](fundamentals/proxies-and-load-balancing.md) · [Reliability](fundamentals/reliability.md) (probably) |
| DNSstuff (SolarWinds), "The Five Most Common Load Balancing Methods" | [Proxies and load balancing](fundamentals/proxies-and-load-balancing.md) |
| ScyllaDB glossary, "PACELC Theorem" | [Distributed consistency](fundamentals/distributed-consistency.md) (probably) |
| [Colin Scott, "Latency Numbers Every Programmer Should Know"](https://colin-scott.github.io/personal_website/research/interactive_latency.html), after Jeff Dean, "Numbers Everyone Should Know" | [Numbers every programmer should know](fundamentals/latency-numbers.md) |

## Not identified

These parts are third-party, but their original author has not been found yet. If you recognise one, please open an issue.

- [High-load architecture](patterns/high-load-architecture.md) (pattern one-liners; N-tier, CQRS and MapReduce diagrams)
- [Microservices design patterns](patterns/microservices.md) (circuit breaker diagram, event-driven and saga infographics)
- [Networking](fundamentals/networking.md) (TCP/UDP and OSI images)
- [CDN](fundamentals/cdn.md) (edge-server map and request-flow figure)
- [Security](fundamentals/security.md) (password-hashing diagrams, authentication summary and JWT diagram)
- [Proxies and load balancing](fundamentals/proxies-and-load-balancing.md) (proxy and load balancing strategy paragraphs)
- [Consistent Hashing](fundamentals/consistent-hashing.md) (ring illustration)
- [Distributed consistency](fundamentals/distributed-consistency.md) (CAP diagram)
- [Caching](fundamentals/caching.md) ("Remember" callout and LRU/LFU graphic)
- [DDoS attacks](fundamentals/ddos.md) (attack descriptions and diagrams, probably from DDoS-vendor learning centres)
- [Storage physics](fundamentals/storage-physics.md) (HDD video frames, DRAM cell grid and comparison table)
- [Backups](fundamentals/backups.md) (incremental and differential backup diagrams)
- [SQL Database](fundamentals/databases/sql.md) (some images and text)
- [Cassandra](fundamentals/databases/cassandra.md) ("Storage layer" figure)
- [SQL vs NoSQL](fundamentals/databases/sql-vs-nosql.md) (figure 4.4, database flowchart and OLTP/OLAP diagram)
- [Design a chat system](case-studies/chat-system.md) (end-to-end encryption figure)
- [Design an Amazon S3 or Object Storage](case-studies/object-storage.md) (video frames)
- [Design a Dropbox](case-studies/dropbox.md) (video frame)
- [Design Amazon Prime Video](case-studies/prime-video.md) (mock-interview screenshots)
- [Twitter API](case-studies/twitter-api.md) (video slide)
- [URL shortening system questions about system](case-studies/url-shortener-questions.md) (course notes)
- [Design TikTok/Instagram reels system](case-studies/tiktok-reels.md) (diagram)
- [Online Judge for coding contests](case-studies/online-judge.md) (video frame)

## Pasted illustrations in Excalidraw boards

Some boards include pasted third-party illustrations or screenshots. They are not covered by this repository's license, and each of these pages says so at the top. The figures on the rate limiter board are from Hello Interview (see Courses above); the authors of the others are not identified yet.

- [Design Google Docs](solutions/google-docs.md)
- [Design Live Comments](solutions/live-comments.md)
- [Design a Messenger](solutions/messenger.md)
- [Design a Group Messenger](solutions/messenger-group.md)
- [Design a Rate Limiter](solutions/rate-limiter.md)
- [Design Uber](solutions/uber.md)

## Origin to be confirmed

- [Downloading User Data](case-studies/user-data-export.md)
- [Design Instagram #2](case-studies/instagram-2.md)

## Reusing this repository

When you reuse material covered by the CC BY 4.0 license, credit it like this:

> "Awesome System Design" by [@linnykoleh](https://github.com/linnykoleh), https://github.com/linnykoleh/awesome-system-design, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Say whether you changed the material. Third-party parts keep their own authors and licenses: credit them as their Source notes and this page say.

## Corrections

If you are the author of material used here and the credit is wrong or missing, or you want it removed, please open an issue or a pull request (see [CONTRIBUTING.md](CONTRIBUTING.md)).
