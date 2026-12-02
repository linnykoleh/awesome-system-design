<p align="center">
  <img src="assets/banner.png" width="100%" alt="Awesome System Design: system design problems solved in Excalidraw, interview playbook and fundamentals">
</p>

<h1 align="center">Awesome System Design</h1>

<p align="center">System design interview problems solved in Excalidraw, with an interview playbook, fundamentals and patterns.</p>

<!-- BEGIN GENERATED: badges -->

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-CC%20BY%204.0-lightgrey.svg" alt="License: CC BY 4.0"></a>
  <a href="solutions/README.md"><img src="https://img.shields.io/badge/solutions-36-blue.svg" alt="Solutions: 36"></a>
</p>

<!-- END GENERATED: badges -->

A system design notebook built around interview problems drawn in Excalidraw. Each solution page shows the full diagram with its editable source and lays out what the board covers: requirements, estimates, core entities, API, data model, architecture and deep dives. Around the solutions sit an interview playbook, distributed-systems fundamentals, recurring patterns and study notes on classic design problems from books, courses and other sources; every borrowed page names its source at the top.

## How to use this repo

- **Preparing for an interview?** Start with the [interview playbook](playbook/README.md): the framework, common trade-offs, a cheat sheet and typical bottlenecks.
- **Practising?** Pick a [solution](solutions/README.md), try the problem yourself first, then compare your design with the diagram and the deep dives.
- **Going deeper?** Read the [fundamentals](fundamentals/README.md) and [patterns](patterns/README.md) behind the solutions.

## Solutions

<!-- BEGIN GENERATED: solutions-gallery -->

36 problems, grouped by the kind of system.

### Infrastructure & platform

<table>
<tr>
<td align="center" valign="top" width="33%"><a href="solutions/alert-notification-system.md"><img src="excalidraw/thumbnails/alert-notification-system.jpg" width="240" alt="Alert Notification System diagram"></a><br><a href="solutions/alert-notification-system.md"><b>Alert Notification System</b></a><br><sub>message queue · deduplication · escalation policy / on-call scheduling</sub></td>
<td align="center" valign="top" width="33%"><a href="solutions/distributed-cache.md"><img src="excalidraw/thumbnails/distributed-cache.jpg" width="240" alt="Distributed Cache diagram"></a><br><a href="solutions/distributed-cache.md"><b>Distributed Cache</b></a><br><sub>consistent hashing · LRU eviction · hot key replication with key suffixes</sub></td>
<td align="center" valign="top" width="33%"><a href="solutions/ip-access-control-gateway.md"><img src="excalidraw/thumbnails/ip-access-control-gateway.jpg" width="240" alt="IP Access Control Gateway diagram"></a><br><a href="solutions/ip-access-control-gateway.md"><b>IP Access Control Gateway</b></a><br><sub>cache-aside cache · distributed lock · cache warming and refresh-ahead</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><a href="solutions/job-scheduler-service.md"><img src="excalidraw/thumbnails/job-scheduler-service.jpg" width="240" alt="Job Scheduler diagram"></a><br><a href="solutions/job-scheduler-service.md"><b>Job Scheduler</b></a><br><sub>scheduler / delayed jobs · distributed lock · retries with backoff</sub></td>
<td align="center" valign="top" width="33%"><a href="solutions/payment-system.md"><img src="excalidraw/thumbnails/payment-system.jpg" width="240" alt="Payment System diagram"></a><br><a href="solutions/payment-system.md"><b>Payment System</b></a><br><sub>change data capture (CDC) · third-party payment integration · reconciliation of timed-out transactions</sub></td>
<td align="center" valign="top" width="33%"><a href="solutions/rate-limiter.md"><img src="excalidraw/thumbnails/rate-limiter.jpg" width="240" alt="Rate Limiter diagram"></a><br><a href="solutions/rate-limiter.md"><b>Rate Limiter</b></a><br><sub>rate limiting · consistent hashing · atomic read-modify-write with Lua scripts</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><a href="solutions/url-shortener.md"><img src="excalidraw/thumbnails/url-shortener.jpg" width="240" alt="URL Shortener diagram"></a><br><a href="solutions/url-shortener.md"><b>URL Shortener</b></a><br><sub>global counter with base62 encoding · read-through cache (LRU) · read replicas</sub></td>
<td align="center" valign="top" width="33%"><a href="solutions/delete-users-data.md"><img src="excalidraw/thumbnails/delete-users-data.jpg" width="240" alt="User Data Deletion Service diagram"></a><br><a href="solutions/delete-users-data.md"><b>User Data Deletion Service</b></a><br><sub>pub/sub · idempotency keys · data retention / deletion</sub></td>
<td align="center" valign="top" width="33%"><a href="solutions/web-crawler.md"><img src="excalidraw/thumbnails/web-crawler.jpg" width="240" alt="Web Crawler diagram"></a><br><a href="solutions/web-crawler.md"><b>Web Crawler</b></a><br><sub>message queue · dead-letter queue · retries with backoff</sub></td>
</tr>
</table>

### Search & analytics

<table>
<tr>
<td align="center" valign="top" width="33%"><a href="solutions/ad-click-aggregator.md"><img src="excalidraw/thumbnails/ad-click-aggregator.jpg" width="240" alt="Ad Click Aggregator diagram"></a><br><a href="solutions/ad-click-aggregator.md"><b>Ad Click Aggregator</b></a><br><sub>stream processing · batch processing (MapReduce) · deduplication</sub></td>
<td align="center" valign="top" width="33%"><a href="solutions/logging-system.md"><img src="excalidraw/thumbnails/logging-system.jpg" width="240" alt="Distributed Logging System diagram"></a><br><a href="solutions/logging-system.md"><b>Distributed Logging System</b></a><br><sub>message queue · change data capture (CDC) · search index</sub></td>
<td align="center" valign="top" width="33%"><a href="solutions/metrics-monitoring.md"><img src="excalidraw/thumbnails/metrics-monitoring.jpg" width="240" alt="Metrics Monitoring System diagram"></a><br><a href="solutions/metrics-monitoring.md"><b>Metrics Monitoring System</b></a><br><sub>time-series storage · stream processing · rollup / downsampling</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><a href="solutions/post-search.md"><img src="excalidraw/thumbnails/post-search.jpg" width="240" alt="Post Search diagram"></a><br><a href="solutions/post-search.md"><b>Post Search</b></a><br><sub>search index · change data capture (CDC) · hot/cold storage tiering</sub></td>
<td align="center" valign="top" width="33%"><a href="solutions/top-k.md"><img src="excalidraw/thumbnails/top-k.jpg" width="240" alt="Top K Most Viewed Videos diagram"></a><br><a href="solutions/top-k.md"><b>Top K Most Viewed Videos</b></a><br><sub>stream processing · sharding / partitioning · pre-aggregation by time window</sub></td>
<td align="center" valign="top" width="33%"><a href="solutions/yelp.md"><img src="excalidraw/thumbnails/yelp.jpg" width="240" alt="Yelp diagram"></a><br><a href="solutions/yelp.md"><b>Yelp</b></a><br><sub>search index · geospatial index · read replicas</sub></td>
</tr>
</table>

### Social & content

<table>
<tr>
<td align="center" valign="top" width="33%"><a href="solutions/instagram.md"><img src="excalidraw/thumbnails/instagram.jpg" width="240" alt="Instagram diagram"></a><br><a href="solutions/instagram.md"><b>Instagram</b></a><br><sub>fan-out on write · fan-out on read · pre-signed URLs</sub></td>
<td align="center" valign="top" width="33%"><a href="solutions/news-aggregator.md"><img src="excalidraw/thumbnails/news-aggregator.jpg" width="240" alt="News Aggregator diagram"></a><br><a href="solutions/news-aggregator.md"><b>News Aggregator</b></a><br><sub>change data capture (CDC) · worker pool · cursor-based pagination</sub></td>
<td align="center" valign="top" width="33%"><a href="solutions/news-feed.md"><img src="excalidraw/thumbnails/news-feed.jpg" width="240" alt="News Feed diagram"></a><br><a href="solutions/news-feed.md"><b>News Feed</b></a><br><sub>fan-out on write · fan-out on read · denormalization</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><a href="solutions/strava.md"><img src="excalidraw/thumbnails/strava.jpg" width="240" alt="Strava diagram"></a><br><a href="solutions/strava.md"><b>Strava</b></a><br><sub>top-K / heap · client-side offline buffering and sync · client polling</sub></td>
<td align="center" valign="top" width="33%"><a href="solutions/tinder.md"><img src="excalidraw/thumbnails/tinder.jpg" width="240" alt="Tinder diagram"></a><br><a href="solutions/tinder.md"><b>Tinder</b></a><br><sub>atomic match check in Redis · write-optimized store (Cassandra) · search index</sub></td>
<td align="center" valign="top" width="33%"><a href="solutions/youtube.md"><img src="excalidraw/thumbnails/youtube.jpg" width="240" alt="YouTube diagram"></a><br><a href="solutions/youtube.md"><b>YouTube</b></a><br><sub>pre-signed URLs · media transcoding pipeline · adaptive bitrate streaming (HLS/DASH)</sub></td>
</tr>
</table>

### Messaging & real-time

<table>
<tr>
<td align="center" valign="top" width="33%"><a href="solutions/chatgpt.md"><img src="excalidraw/thumbnails/chatgpt.jpg" width="240" alt="ChatGPT diagram"></a><br><a href="solutions/chatgpt.md"><b>ChatGPT</b></a><br><sub>server-sent events (SSE) · LLM inference serving · Redis Streams token log (resumable stream)</sub></td>
<td align="center" valign="top" width="33%"><a href="solutions/messenger-group.md"><img src="excalidraw/thumbnails/messenger-group.jpg" width="240" alt="Group Messenger diagram"></a><br><a href="solutions/messenger-group.md"><b>Group Messenger</b></a><br><sub>WebSockets · pub/sub · offline inbox</sub></td>
<td align="center" valign="top" width="33%"><a href="solutions/live-comments.md"><img src="excalidraw/thumbnails/live-comments.jpg" width="240" alt="Live Comments diagram"></a><br><a href="solutions/live-comments.md"><b>Live Comments</b></a><br><sub>server-sent events (SSE) · pub/sub · sharding / partitioning</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><a href="solutions/messenger.md"><img src="excalidraw/thumbnails/messenger.jpg" width="240" alt="Messenger diagram"></a><br><a href="solutions/messenger.md"><b>Messenger</b></a><br><sub>WebSockets · pub/sub · connection registry (user -&gt; server hash)</sub></td>
<td align="center" valign="top" width="33%"><a href="solutions/online-chess.md"><img src="excalidraw/thumbnails/online-chess.jpg" width="240" alt="Online Chess diagram"></a><br><a href="solutions/online-chess.md"><b>Online Chess</b></a><br><sub>WebSockets · stateful authoritative game server · sorted-set ranking (Redis)</sub></td>
<td width="33%"></td>
</tr>
</table>

### Collaboration & files

<table>
<tr>
<td align="center" valign="top" width="33%"><a href="solutions/dropbox.md"><img src="excalidraw/thumbnails/dropbox.jpg" width="240" alt="Dropbox diagram"></a><br><a href="solutions/dropbox.md"><b>Dropbox</b></a><br><sub>pre-signed URLs · chunked / multipart upload · event streaming</sub></td>
<td align="center" valign="top" width="33%"><a href="solutions/google-docs.md"><img src="excalidraw/thumbnails/google-docs.jpg" width="240" alt="Google Docs diagram"></a><br><a href="solutions/google-docs.md"><b>Google Docs</b></a><br><sub>WebSockets · OT / CRDT · service discovery (ZooKeeper)</sub></td>
<td align="center" valign="top" width="33%"><a href="solutions/leetcode.md"><img src="excalidraw/thumbnails/leetcode.jpg" width="240" alt="LeetCode diagram"></a><br><a href="solutions/leetcode.md"><b>LeetCode</b></a><br><sub>sandboxed code execution (containers) · message queue · sorted-set leaderboard (Redis)</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><a href="solutions/miro.md"><img src="excalidraw/thumbnails/miro.jpg" width="240" alt="Miro diagram"></a><br><a href="solutions/miro.md"><b>Miro</b></a><br><sub>WebSockets · pub/sub · OT / CRDT</sub></td>
<td width="33%"></td>
<td width="33%"></td>
</tr>
</table>

### Marketplaces & booking

<table>
<tr>
<td align="center" valign="top" width="33%"><a href="solutions/local-delivery-service.md"><img src="excalidraw/thumbnails/local-delivery-service.jpg" width="240" alt="Local Delivery Service diagram"></a><br><a href="solutions/local-delivery-service.md"><b>Local Delivery Service</b></a><br><sub>sharding / partitioning · read replicas · third-party travel-time API</sub></td>
<td align="center" valign="top" width="33%"><a href="solutions/mcdonalds.md"><img src="excalidraw/thumbnails/mcdonalds.jpg" width="240" alt="McDonald&#x27;s Order Tracking diagram"></a><br><a href="solutions/mcdonalds.md"><b>McDonald&#x27;s Order Tracking</b></a><br><sub>transactional outbox · change data capture (CDC) · server-sent events (SSE)</sub></td>
<td align="center" valign="top" width="33%"><a href="solutions/online-auction.md"><img src="excalidraw/thumbnails/online-auction.jpg" width="240" alt="Online Auction diagram"></a><br><a href="solutions/online-auction.md"><b>Online Auction</b></a><br><sub>event streaming · pessimistic locking · server-sent events (SSE)</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><a href="solutions/ticketmaster.md"><img src="excalidraw/thumbnails/ticketmaster.jpg" width="240" alt="Ticketmaster diagram"></a><br><a href="solutions/ticketmaster.md"><b>Ticketmaster</b></a><br><sub>distributed lock · two-phase reservation (reserve -&gt; confirm) · virtual waiting queue</sub></td>
<td align="center" valign="top" width="33%"><a href="solutions/tutoring-marketplace.md"><img src="excalidraw/thumbnails/tutoring-marketplace.jpg" width="240" alt="Tutoring Marketplace diagram"></a><br><a href="solutions/tutoring-marketplace.md"><b>Tutoring Marketplace</b></a><br><sub>two-phase reservation (reserve -&gt; confirm) · saga · transactional outbox</sub></td>
<td align="center" valign="top" width="33%"><a href="solutions/uber.md"><img src="excalidraw/thumbnails/uber.jpg" width="240" alt="Uber diagram"></a><br><a href="solutions/uber.md"><b>Uber</b></a><br><sub>geospatial index · distributed lock · message queue</sub></td>
</tr>
</table>

<!-- END GENERATED: solutions-gallery -->

<details>
<summary><b>Patterns → problems</b>: which solutions use which building block</summary>

<!-- BEGIN GENERATED: patterns-index -->

| Pattern | Used in | Solutions |
| --- | --- | --- |
| rate limiting | 35 | [Alert Notification System](solutions/alert-notification-system.md), [IP Access Control Gateway](solutions/ip-access-control-gateway.md), [Job Scheduler](solutions/job-scheduler-service.md), [Payment System](solutions/payment-system.md), [Rate Limiter](solutions/rate-limiter.md), [URL Shortener](solutions/url-shortener.md), [User Data Deletion Service](solutions/delete-users-data.md), [Web Crawler](solutions/web-crawler.md), [Ad Click Aggregator](solutions/ad-click-aggregator.md), [Distributed Logging System](solutions/logging-system.md), [Metrics Monitoring System](solutions/metrics-monitoring.md), [Post Search](solutions/post-search.md), [Top K Most Viewed Videos](solutions/top-k.md), [Yelp](solutions/yelp.md), [Instagram](solutions/instagram.md), [News Aggregator](solutions/news-aggregator.md), [News Feed](solutions/news-feed.md), [Strava](solutions/strava.md), [Tinder](solutions/tinder.md), [YouTube](solutions/youtube.md), [ChatGPT](solutions/chatgpt.md), [Group Messenger](solutions/messenger-group.md), [Live Comments](solutions/live-comments.md), [Messenger](solutions/messenger.md), [Online Chess](solutions/online-chess.md), [Dropbox](solutions/dropbox.md), [Google Docs](solutions/google-docs.md), [LeetCode](solutions/leetcode.md), [Miro](solutions/miro.md), [Local Delivery Service](solutions/local-delivery-service.md), [McDonald's Order Tracking](solutions/mcdonalds.md), [Online Auction](solutions/online-auction.md), [Ticketmaster](solutions/ticketmaster.md), [Tutoring Marketplace](solutions/tutoring-marketplace.md), [Uber](solutions/uber.md) |
| API gateway | 34 | [Alert Notification System](solutions/alert-notification-system.md), [IP Access Control Gateway](solutions/ip-access-control-gateway.md), [Job Scheduler](solutions/job-scheduler-service.md), [Payment System](solutions/payment-system.md), [Rate Limiter](solutions/rate-limiter.md), [URL Shortener](solutions/url-shortener.md), [User Data Deletion Service](solutions/delete-users-data.md), [Ad Click Aggregator](solutions/ad-click-aggregator.md), [Distributed Logging System](solutions/logging-system.md), [Metrics Monitoring System](solutions/metrics-monitoring.md), [Post Search](solutions/post-search.md), [Top K Most Viewed Videos](solutions/top-k.md), [Yelp](solutions/yelp.md), [Instagram](solutions/instagram.md), [News Aggregator](solutions/news-aggregator.md), [News Feed](solutions/news-feed.md), [Strava](solutions/strava.md), [Tinder](solutions/tinder.md), [YouTube](solutions/youtube.md), [ChatGPT](solutions/chatgpt.md), [Group Messenger](solutions/messenger-group.md), [Live Comments](solutions/live-comments.md), [Messenger](solutions/messenger.md), [Online Chess](solutions/online-chess.md), [Dropbox](solutions/dropbox.md), [Google Docs](solutions/google-docs.md), [LeetCode](solutions/leetcode.md), [Miro](solutions/miro.md), [Local Delivery Service](solutions/local-delivery-service.md), [McDonald's Order Tracking](solutions/mcdonalds.md), [Online Auction](solutions/online-auction.md), [Ticketmaster](solutions/ticketmaster.md), [Tutoring Marketplace](solutions/tutoring-marketplace.md), [Uber](solutions/uber.md) |
| authentication & authorization | 33 | [Alert Notification System](solutions/alert-notification-system.md), [IP Access Control Gateway](solutions/ip-access-control-gateway.md), [Job Scheduler](solutions/job-scheduler-service.md), [Payment System](solutions/payment-system.md), [Rate Limiter](solutions/rate-limiter.md), [User Data Deletion Service](solutions/delete-users-data.md), [Ad Click Aggregator](solutions/ad-click-aggregator.md), [Distributed Logging System](solutions/logging-system.md), [Metrics Monitoring System](solutions/metrics-monitoring.md), [Post Search](solutions/post-search.md), [Top K Most Viewed Videos](solutions/top-k.md), [Yelp](solutions/yelp.md), [Instagram](solutions/instagram.md), [News Aggregator](solutions/news-aggregator.md), [News Feed](solutions/news-feed.md), [Strava](solutions/strava.md), [Tinder](solutions/tinder.md), [YouTube](solutions/youtube.md), [ChatGPT](solutions/chatgpt.md), [Group Messenger](solutions/messenger-group.md), [Live Comments](solutions/live-comments.md), [Messenger](solutions/messenger.md), [Online Chess](solutions/online-chess.md), [Dropbox](solutions/dropbox.md), [Google Docs](solutions/google-docs.md), [LeetCode](solutions/leetcode.md), [Miro](solutions/miro.md), [Local Delivery Service](solutions/local-delivery-service.md), [McDonald's Order Tracking](solutions/mcdonalds.md), [Online Auction](solutions/online-auction.md), [Ticketmaster](solutions/ticketmaster.md), [Tutoring Marketplace](solutions/tutoring-marketplace.md), [Uber](solutions/uber.md) |
| load balancer | 33 | [Alert Notification System](solutions/alert-notification-system.md), [IP Access Control Gateway](solutions/ip-access-control-gateway.md), [Job Scheduler](solutions/job-scheduler-service.md), [Payment System](solutions/payment-system.md), [Rate Limiter](solutions/rate-limiter.md), [URL Shortener](solutions/url-shortener.md), [User Data Deletion Service](solutions/delete-users-data.md), [Ad Click Aggregator](solutions/ad-click-aggregator.md), [Distributed Logging System](solutions/logging-system.md), [Metrics Monitoring System](solutions/metrics-monitoring.md), [Post Search](solutions/post-search.md), [Top K Most Viewed Videos](solutions/top-k.md), [Yelp](solutions/yelp.md), [Instagram](solutions/instagram.md), [News Aggregator](solutions/news-aggregator.md), [News Feed](solutions/news-feed.md), [Strava](solutions/strava.md), [Tinder](solutions/tinder.md), [YouTube](solutions/youtube.md), [ChatGPT](solutions/chatgpt.md), [Group Messenger](solutions/messenger-group.md), [Live Comments](solutions/live-comments.md), [Messenger](solutions/messenger.md), [Online Chess](solutions/online-chess.md), [Dropbox](solutions/dropbox.md), [Google Docs](solutions/google-docs.md), [LeetCode](solutions/leetcode.md), [Miro](solutions/miro.md), [Local Delivery Service](solutions/local-delivery-service.md), [McDonald's Order Tracking](solutions/mcdonalds.md), [Online Auction](solutions/online-auction.md), [Tutoring Marketplace](solutions/tutoring-marketplace.md), [Uber](solutions/uber.md) |
| sharding / partitioning | 17 | [Alert Notification System](solutions/alert-notification-system.md), [Distributed Cache](solutions/distributed-cache.md), [Payment System](solutions/payment-system.md), [Rate Limiter](solutions/rate-limiter.md), [URL Shortener](solutions/url-shortener.md), [Web Crawler](solutions/web-crawler.md), [Ad Click Aggregator](solutions/ad-click-aggregator.md), [Post Search](solutions/post-search.md), [Top K Most Viewed Videos](solutions/top-k.md), [Instagram](solutions/instagram.md), [News Aggregator](solutions/news-aggregator.md), [Live Comments](solutions/live-comments.md), [Dropbox](solutions/dropbox.md), [Local Delivery Service](solutions/local-delivery-service.md), [Online Auction](solutions/online-auction.md), [Tutoring Marketplace](solutions/tutoring-marketplace.md), [Uber](solutions/uber.md) |
| object storage | 14 | [Payment System](solutions/payment-system.md), [Web Crawler](solutions/web-crawler.md), [Ad Click Aggregator](solutions/ad-click-aggregator.md), [Post Search](solutions/post-search.md), [Instagram](solutions/instagram.md), [News Aggregator](solutions/news-aggregator.md), [Strava](solutions/strava.md), [YouTube](solutions/youtube.md), [Group Messenger](solutions/messenger-group.md), [Messenger](solutions/messenger.md), [Dropbox](solutions/dropbox.md), [Google Docs](solutions/google-docs.md), [Miro](solutions/miro.md), [Tutoring Marketplace](solutions/tutoring-marketplace.md) |
| message queue | 13 | [Alert Notification System](solutions/alert-notification-system.md), [Job Scheduler](solutions/job-scheduler-service.md), [User Data Deletion Service](solutions/delete-users-data.md), [Web Crawler](solutions/web-crawler.md), [Distributed Logging System](solutions/logging-system.md), [Instagram](solutions/instagram.md), [News Aggregator](solutions/news-aggregator.md), [News Feed](solutions/news-feed.md), [YouTube](solutions/youtube.md), [ChatGPT](solutions/chatgpt.md), [LeetCode](solutions/leetcode.md), [Online Auction](solutions/online-auction.md), [Uber](solutions/uber.md) |
| scheduler / delayed jobs | 11 | [Alert Notification System](solutions/alert-notification-system.md), [Distributed Cache](solutions/distributed-cache.md), [Job Scheduler](solutions/job-scheduler-service.md), [Ad Click Aggregator](solutions/ad-click-aggregator.md), [Metrics Monitoring System](solutions/metrics-monitoring.md), [Top K Most Viewed Videos](solutions/top-k.md), [News Aggregator](solutions/news-aggregator.md), [Tinder](solutions/tinder.md), [Group Messenger](solutions/messenger-group.md), [Messenger](solutions/messenger.md), [Tutoring Marketplace](solutions/tutoring-marketplace.md) |
| change data capture (CDC) | 10 | [Alert Notification System](solutions/alert-notification-system.md), [Payment System](solutions/payment-system.md), [Distributed Logging System](solutions/logging-system.md), [Post Search](solutions/post-search.md), [Yelp](solutions/yelp.md), [News Aggregator](solutions/news-aggregator.md), [Tinder](solutions/tinder.md), [McDonald's Order Tracking](solutions/mcdonalds.md), [Ticketmaster](solutions/ticketmaster.md), [Tutoring Marketplace](solutions/tutoring-marketplace.md) |
| event streaming | 10 | [Payment System](solutions/payment-system.md), [Ad Click Aggregator](solutions/ad-click-aggregator.md), [Metrics Monitoring System](solutions/metrics-monitoring.md), [Post Search](solutions/post-search.md), [Top K Most Viewed Videos](solutions/top-k.md), [Dropbox](solutions/dropbox.md), [Miro](solutions/miro.md), [McDonald's Order Tracking](solutions/mcdonalds.md), [Online Auction](solutions/online-auction.md), [Tutoring Marketplace](solutions/tutoring-marketplace.md) |
| worker pool | 10 | [Job Scheduler](solutions/job-scheduler-service.md), [Web Crawler](solutions/web-crawler.md), [Instagram](solutions/instagram.md), [News Aggregator](solutions/news-aggregator.md), [News Feed](solutions/news-feed.md), [ChatGPT](solutions/chatgpt.md), [Online Chess](solutions/online-chess.md), [LeetCode](solutions/leetcode.md), [Miro](solutions/miro.md), [McDonald's Order Tracking](solutions/mcdonalds.md) |
| CDN | 9 | [URL Shortener](solutions/url-shortener.md), [Post Search](solutions/post-search.md), [Instagram](solutions/instagram.md), [News Aggregator](solutions/news-aggregator.md), [News Feed](solutions/news-feed.md), [YouTube](solutions/youtube.md), [Miro](solutions/miro.md), [Ticketmaster](solutions/ticketmaster.md), [Tutoring Marketplace](solutions/tutoring-marketplace.md) |
| pub/sub | 8 | [User Data Deletion Service](solutions/delete-users-data.md), [Group Messenger](solutions/messenger-group.md), [Live Comments](solutions/live-comments.md), [Messenger](solutions/messenger.md), [Online Chess](solutions/online-chess.md), [Miro](solutions/miro.md), [McDonald's Order Tracking](solutions/mcdonalds.md), [Online Auction](solutions/online-auction.md) |
| WebSockets | 8 | [News Aggregator](solutions/news-aggregator.md), [Group Messenger](solutions/messenger-group.md), [Messenger](solutions/messenger.md), [Online Chess](solutions/online-chess.md), [Google Docs](solutions/google-docs.md), [Miro](solutions/miro.md), [Ticketmaster](solutions/ticketmaster.md), [Tutoring Marketplace](solutions/tutoring-marketplace.md) |
| pre-signed URLs | 7 | [Instagram](solutions/instagram.md), [YouTube](solutions/youtube.md), [Group Messenger](solutions/messenger-group.md), [Messenger](solutions/messenger.md), [Dropbox](solutions/dropbox.md), [Miro](solutions/miro.md), [Tutoring Marketplace](solutions/tutoring-marketplace.md) |
| chunked / multipart upload | 6 | [Instagram](solutions/instagram.md), [YouTube](solutions/youtube.md), [Group Messenger](solutions/messenger-group.md), [Messenger](solutions/messenger.md), [Dropbox](solutions/dropbox.md), [Miro](solutions/miro.md) |
| read replicas | 6 | [Distributed Cache](solutions/distributed-cache.md), [URL Shortener](solutions/url-shortener.md), [Yelp](solutions/yelp.md), [News Aggregator](solutions/news-aggregator.md), [Local Delivery Service](solutions/local-delivery-service.md), [Tutoring Marketplace](solutions/tutoring-marketplace.md) |
| search index | 6 | [Distributed Logging System](solutions/logging-system.md), [Post Search](solutions/post-search.md), [Yelp](solutions/yelp.md), [Tinder](solutions/tinder.md), [Ticketmaster](solutions/ticketmaster.md), [Tutoring Marketplace](solutions/tutoring-marketplace.md) |
| server-sent events (SSE) | 5 | [ChatGPT](solutions/chatgpt.md), [Live Comments](solutions/live-comments.md), [McDonald's Order Tracking](solutions/mcdonalds.md), [Online Auction](solutions/online-auction.md), [Ticketmaster](solutions/ticketmaster.md) |
| cache-aside cache | 4 | [IP Access Control Gateway](solutions/ip-access-control-gateway.md), [Distributed Logging System](solutions/logging-system.md), [Post Search](solutions/post-search.md), [Tutoring Marketplace](solutions/tutoring-marketplace.md) |
| data retention / deletion | 4 | [User Data Deletion Service](solutions/delete-users-data.md), [Distributed Logging System](solutions/logging-system.md), [Group Messenger](solutions/messenger-group.md), [Messenger](solutions/messenger.md) |
| deduplication | 4 | [Alert Notification System](solutions/alert-notification-system.md), [Job Scheduler](solutions/job-scheduler-service.md), [Web Crawler](solutions/web-crawler.md), [Ad Click Aggregator](solutions/ad-click-aggregator.md) |
| distributed lock | 4 | [IP Access Control Gateway](solutions/ip-access-control-gateway.md), [Job Scheduler](solutions/job-scheduler-service.md), [Ticketmaster](solutions/ticketmaster.md), [Uber](solutions/uber.md) |
| third-party payment integration | 4 | [Payment System](solutions/payment-system.md), [McDonald's Order Tracking](solutions/mcdonalds.md), [Ticketmaster](solutions/ticketmaster.md), [Tutoring Marketplace](solutions/tutoring-marketplace.md) |
| consistent hashing | 3 | [Distributed Cache](solutions/distributed-cache.md), [Rate Limiter](solutions/rate-limiter.md), [News Aggregator](solutions/news-aggregator.md) |
| dead-letter queue | 3 | [Alert Notification System](solutions/alert-notification-system.md), [Job Scheduler](solutions/job-scheduler-service.md), [Web Crawler](solutions/web-crawler.md) |
| denormalization | 3 | [Yelp](solutions/yelp.md), [News Feed](solutions/news-feed.md), [Online Auction](solutions/online-auction.md) |
| idempotency keys | 3 | [Job Scheduler](solutions/job-scheduler-service.md), [User Data Deletion Service](solutions/delete-users-data.md), [Tutoring Marketplace](solutions/tutoring-marketplace.md) |
| presence / heartbeats | 3 | [Group Messenger](solutions/messenger-group.md), [Messenger](solutions/messenger.md), [Tutoring Marketplace](solutions/tutoring-marketplace.md) |
| replication & failover | 3 | [Distributed Cache](solutions/distributed-cache.md), [IP Access Control Gateway](solutions/ip-access-control-gateway.md), [News Aggregator](solutions/news-aggregator.md) |
| sticky sessions | 3 | [Group Messenger](solutions/messenger-group.md), [Google Docs](solutions/google-docs.md), [Miro](solutions/miro.md) |
| stream processing | 3 | [Ad Click Aggregator](solutions/ad-click-aggregator.md), [Metrics Monitoring System](solutions/metrics-monitoring.md), [Top K Most Viewed Videos](solutions/top-k.md) |
| client polling | 2 | [Strava](solutions/strava.md), [LeetCode](solutions/leetcode.md) |
| fan-out on read | 2 | [Instagram](solutions/instagram.md), [News Feed](solutions/news-feed.md) |
| fan-out on write | 2 | [Instagram](solutions/instagram.md), [News Feed](solutions/news-feed.md) |
| geospatial index | 2 | [Yelp](solutions/yelp.md), [Uber](solutions/uber.md) |
| media transcoding pipeline | 2 | [Instagram](solutions/instagram.md), [YouTube](solutions/youtube.md) |
| OT / CRDT | 2 | [Google Docs](solutions/google-docs.md), [Miro](solutions/miro.md) |
| retries with backoff | 2 | [Job Scheduler](solutions/job-scheduler-service.md), [Web Crawler](solutions/web-crawler.md) |
| saga | 2 | [Tinder](solutions/tinder.md), [Tutoring Marketplace](solutions/tutoring-marketplace.md) |
| transactional outbox | 2 | [McDonald's Order Tracking](solutions/mcdonalds.md), [Tutoring Marketplace](solutions/tutoring-marketplace.md) |
| two-phase reservation (reserve -> confirm) | 2 | [Ticketmaster](solutions/ticketmaster.md), [Tutoring Marketplace](solutions/tutoring-marketplace.md) |
| write batching | 2 | [Distributed Cache](solutions/distributed-cache.md), [Post Search](solutions/post-search.md) |

Patterns used by a single solution are listed in [solutions/README.md](solutions/README.md).

<!-- END GENERATED: patterns-index -->

</details>

## What else is inside

| Section | What you will find |
| --- | --- |
| [Interview playbook](playbook/README.md) | How to run a system design interview: framework, trade-offs, cheat sheet, bottlenecks. |
| [Fundamentals](fundamentals/README.md) | Networking, CDN, load balancing, caching, queues, consistency, reliability and more. |
| [Databases](fundamentals/databases/README.md) | SQL and NoSQL databases, SQL vs NoSQL, Cassandra and Elasticsearch. |
| [Patterns](patterns/README.md) | Recurring solutions: high-load architecture, scaling reads and writes, contention, real-time updates, long-running tasks, sagas, microservices and cloud design patterns. |
| [Case studies](case-studies/README.md) | Study notes on classic design problems from books, courses and other sources, each marked with its source. |
| [Excalidraw boards](excalidraw/README.md) | The editable source of every solution diagram, with links to open each board in the browser. |
| [Figures](images/README.md) | The figures used by the notes and where they come from. |
| [Resources](resources.md) | Courses, books, articles, videos and blogs on system design. |

## Author

Created and maintained by [@linnykoleh](https://github.com/linnykoleh).

If this repository helped you prepare or design, please give it a star so more engineers can find it.

## Contributing

Corrections and suggestions are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Except where otherwise noted, the content of this repository is licensed under [CC BY 4.0](LICENSE).

Third-party figures, excerpts and pasted illustrations belong to their authors and are not covered by this license. The pages that use them say so at the top, and [CREDITS.md](CREDITS.md) lists every source with the pages that use it.

## Where did the old sections go?

This README used to hold all the notes on one long page. They now live in the section pages above. Each line below links to the page that took over an old section, so old links to its headings still land next to the right link.

The full old version is kept at [single-page-readme](https://github.com/linnykoleh/awesome-system-design/blob/single-page-readme/README.MD).

- <a name="-navigation"></a>[How to use this repo](#how-to-use-this-repo)
- <a name="-resources"></a><a name="-courses"></a><a name="-articles"></a><a name="-books"></a><a name="-videos"></a><a name="-github-repositories"></a><a name="️-tech-blogs"></a>[Resources](resources.md)
- <a name="️-excalidraw-system-designs"></a>[Solutions](solutions/README.md)
- <a name="system-design-requirements"></a>[Interview framework](playbook/framework.md)
- <a name="common-tradeoffs"></a><a name="1-consistency-vs-availability-cap"></a><a name="2-strong-vs-eventual-consistency"></a><a name="3-latency-vs-throughput"></a><a name="4-sql-vs-nosql"></a><a name="5-vertical-vs-horizontal-scaling"></a><a name="6-normalization-vs-denormalization"></a><a name="7-monolith-vs-microservices"></a><a name="8-synchronous-vs-asynchronous"></a><a name="9-push-vs-pull"></a><a name="10-batch-vs-stream-processing"></a><a name="11-caching-strategy"></a><a name="12-replication-single-leader--multi-leader--leaderless"></a><a name="13-sharding-strategies"></a><a name="14-rest-vs-grpc-vs-graphql"></a><a name="15-load-balancing-l4-vs-l7"></a><a name="16-stateful-vs-stateless-services"></a><a name="17-optimistic-vs-pessimistic-locking"></a><a name="18-message-delivery-guarantees"></a>[Common tradeoffs](playbook/tradeoffs.md)
- <a name="system-design-cheat-sheet"></a><a name="architecture-tradeoffs-scalability"></a><a name="opening--clarification"></a><a name="high-level-design"></a><a name="scalability--distributed-systems"></a><a name="databases"></a><a name="tradeoffs"></a><a name="senior-level-phrases-experience-confidence"></a><a name="senior-level-architecture-phrases"></a><a name="performance--optimization"></a><a name="production-experience"></a><a name="confidence--communication"></a><a name="emergency-fallback-phrases"></a>[System Design Cheat Sheet](playbook/cheat-sheet.md)
- <a name="common-bottlenecks"></a><a name="database-bottleneck"></a><a name="network-bottleneck"></a><a name="disk-io-bottleneck"></a><a name="hot-partitions-bottleneck"></a><a name="cache-miss-storm-bottleneck"></a>[Common Bottlenecks](playbook/bottlenecks.md)
- <a name="system-design-blueprint-the-ultimate-guide"></a><a name="high-load-applications-architecture"></a><a name="problems"></a><a name="main-principles"></a><a name="simplicity-is-a-key"></a><a name="proper-approach-for-building-high-load-applications"></a><a name="architecture-patterns"></a><a name="load-balancer"></a><a name="n-tier"></a><a name="event-notification"></a><a name="event-carried-state-transfer"></a><a name="event-sourcing"></a><a name="cqrs"></a><a name="map-reduce"></a><a name="microservices"></a>[High-load architecture](patterns/high-load-architecture.md)
- <a name="system-design-basics"></a>[Fundamentals](fundamentals/README.md)
- <a name="networking"></a><a name="web-servers"></a><a name="webservers-in-high-load"></a><a name="nginx"></a><a name="tcp-vs-udp-vs-http"></a><a name="tcp"></a><a name="udp"></a><a name="tcp-vs-udp"></a><a name="http"></a><a name="blocking-vs-non-blocking-io"></a><a name="sockets"></a><a name="connection"></a><a name="blockingnon-blocking-sockets"></a><a name="thread-per-connection-vs-thread-per-request-vs-event-loop"></a><a name="network-protocols"></a><a name="osi-model"></a><a name="dns"></a>[Networking](fundamentals/networking.md)
- <a name="cdn"></a><a name="principal-scheme"></a><a name="edge-computing"></a>[CDN](fundamentals/cdn.md)
- <a name="security"></a><a name="summary-of-web-authentication-and-basic-security"></a><a name="non-functional-requirements-for-security"></a>[Security](fundamentals/security.md)
- <a name="proxies"></a><a name="forward-proxy-and-reverse-proxy"></a><a name="service-discovery"></a><a name="load-balancing-stategies"></a><a name="l4-load-balancer"></a><a name="l7-load-balancer"></a>[Proxies and load balancing](fundamentals/proxies-and-load-balancing.md)
- <a name="consistent-hashing"></a>[Consistent Hashing](fundamentals/consistent-hashing.md)
- <a name="databases-1"></a>[Databases](fundamentals/databases/README.md)
- <a name="sql-database"></a><a name="acid"></a><a name="-acid-relates-to-transactions"></a><a name="explain"></a><a name="views"></a><a name="transactions-isolations-locks"></a><a name="types-of-locks"></a><a name="isolation-levels"></a><a name="replication"></a><a name="replication-stategies"></a><a name="sharding"></a><a name="sharding-stategies"></a><a name="indexing"></a><a name="b-tree"></a><a name="when-to-create-indexes"></a><a name="specialized-indexes"></a><a name="optimization"></a><a name="common-ideas-for-optimization"></a><a name="using-ram-more-than-hdd"></a><a name="increase-the-size-of-your-redo-log-files"></a><a name="define-how-frequently-the-data-in-the-redo-log-is-flushed-to-disk-during-transaction-commits"></a><a name="use-batching-for-reducing-io-operations"></a><a name="use-zero-copy-read-avoid-page-cache"></a>[SQL Database](fundamentals/databases/sql.md)
- <a name="nosql-database"></a><a name="base"></a><a name="acid-related-to-transactions-and-base-related-to-distributed-systems"></a><a name="simple-key-value-store"></a>[NoSQL Database](fundamentals/databases/nosql.md)
- <a name="cassandra"></a><a name="data-model"></a><a name="partitioner"></a><a name="coordinator-node"></a><a name="replication-1"></a><a name="write"></a><a name="read"></a><a name="lsm-tree-compaction"></a>[Cassandra](fundamentals/databases/cassandra.md)
- <a name="elasticsearch"></a><a name="inverted-index"></a>[Elasticsearch](fundamentals/databases/elasticsearch.md)
- <a name="sql-vs-nosql"></a><a name="oltp-vs-olap"></a><a name="oltp-online-transaction-processing-databases"></a><a name="olap-online-analytical-processing-databases"></a><a name="lsm-tree-vs-b-tree"></a>[SQL vs NoSQL](fundamentals/databases/sql-vs-nosql.md)
- <a name="quorum"></a><a name="consensus"></a><a name="strategies-for-merging-data-after-a-partition"></a><a name="cap-theorem"></a><a name="pacelc-theorem"></a>[Distributed consistency](fundamentals/distributed-consistency.md)
- <a name="cache"></a><a name="cache-types"></a><a name="cache-aside"></a><a name="read-write-through"></a><a name="write-back"></a><a name="deduplication-cache"></a><a name="redis"></a><a name="cache-problems"></a>[Caching](fundamentals/caching.md)
- <a name="queue"></a><a name="log-file"></a><a name="index-for-log-files"></a><a name="time-series-data"></a><a name="push-vs-pull"></a><a name="sharding-1"></a><a name="message-delivery-guarantees"></a><a name="kafka"></a><a name="terminology"></a><a name="example-how-consumers-consume-messages-from-topic"></a>[Queues and Kafka](fundamentals/queues-and-kafka.md)
- <a name="bloom-filter"></a>[Bloom filter](fundamentals/bloom-filter.md)
- <a name="autoscaling"></a><a name="how-to-avoid-cascading-failures-in-a-distributed-system"></a><a name="region-vs-availability-zone"></a>[Reliability](fundamentals/reliability.md)
- <a name="resource-monitoring"></a><a name="metrics"></a><a name="load-average"></a><a name="ram-usage"></a><a name="swap-usage"></a><a name="disc-usage"></a><a name="cpu-usage"></a><a name="thread-pool"></a><a name="monitoring-systems"></a><a name="systems"></a><a name="stress-testing"></a>[Monitoring and load testing](fundamentals/monitoring-and-load-testing.md)
- <a name="locking"></a>[Locking](fundamentals/locking.md)
- <a name="numbers-every-programmer-should-know"></a>[Numbers every programmer should know](fundamentals/latency-numbers.md)
- <a name="operational-transformation"></a>[Operational transformation](fundamentals/operational-transformation.md)
- <a name="rest-api-example"></a>[REST API example](fundamentals/rest-api.md)
- <a name="ddos-attacks"></a><a name="kinds-of-ddos-attacks"></a><a name="udp-flood"></a><a name="icmp-ping-flood"></a><a name="dns-amplification-attack"></a><a name="http-flood"></a><a name="slowloris-attack"></a><a name="syn-flood"></a><a name="ping-of-death-attack"></a><a name="how-to-make-dosddos-attack"></a><a name="how-to-protect-nginx"></a>[DDoS attacks](fundamentals/ddos.md)
- <a name="storages-physics"></a><a name="hdd"></a><a name="ram"></a><a name="ssd"></a><a name="comparison-of-hdd-ssd-and-ram"></a>[Storage physics](fundamentals/storage-physics.md)
- <a name="backups"></a><a name="unstructured"></a><a name="full"></a><a name="incremental"></a><a name="differential"></a><a name="reverse-delta"></a><a name="continuous-data-protection"></a>[Backups](fundamentals/backups.md)
- <a name="patterns"></a>[Patterns](patterns/README.md)
- <a name="real-time-updates"></a><a name="client-server-connection-protocols"></a><a name="server-server-pushpull"></a>[Real-time Updates](patterns/real-time-updates.md)
- <a name="dealing-with-contention"></a><a name="conditional-writes"></a><a name="pessimistic-locking"></a><a name="optimistic-concurrency-control"></a><a name="isolation-levels-1"></a><a name="distributed-locks"></a><a name="redis-with-ttl"></a><a name="database-columns"></a><a name="zookeeperetcd"></a>[Dealing with Contention](patterns/contention.md)
- <a name="coordination-multiple-processes-the-saga-pattern"></a><a name="choreography"></a><a name="orchestration"></a>[Multi-step processes (the Saga pattern)](patterns/multi-step-processes.md)
- <a name="scaling-reads"></a><a name="optimize-read-performance-within-your-database"></a><a name="scale-your-database-horizontally"></a><a name="add-external-caching-layers"></a>[Scaling reads](patterns/scaling-reads.md)
- <a name="scaling-writes"></a><a name="vertical-scaling-and-database-choices"></a><a name="sharding-and-partitioning"></a><a name="handling-bursts-with-queues-and-load-shedding"></a><a name="batching-and-hierarchical-aggregation"></a>[Scaling writes](patterns/scaling-writes.md)
- <a name="managing-long-running-tasks"></a><a name="common-system-for-long-running-tasks"></a><a name="handling-repeated-failures"></a>[Managing Long Running Tasks](patterns/long-running-tasks.md)
- <a name="system-design-questions"></a>[Case studies](case-studies/README.md)
- <a name="design-rate-limiter-1"></a><a name="requirements-for-a-rate-limiter"></a><a name="simple-solution-for-a-rate-limiter"></a><a name="token-bucket-algorithm-for-a-rate-limiter"></a><a name="token-bucket-algorithm-code-for-a-rate-limiter"></a><a name="token-bucket-algorithm-classes-for-a-rate-limiter"></a><a name="message-broadcasting-for-a-rate-limiter"></a><a name="how-to-integrate-a-rate-limiter-to-a-system"></a>[Design Rate Limiter #1](case-studies/rate-limiter-1.md)
- <a name="design-rate-limiter-2"></a><a name="what-is-rate-limiter"></a><a name="establish-design-scope-for-rate-limiter"></a><a name="requirements-for-rate-limiter"></a><a name="rate-limiter-types"></a><a name="algorithms-for-rate-limiting"></a><a name="token-bucket-algorithm"></a><a name="leaking-bucket-algorithm"></a><a name="fixed-window-counter-algorithm"></a><a name="sliding-window-log-algorithm"></a><a name="sliding-window-counter-algorithm"></a><a name="detailed-design-for-rate-limiter"></a><a name="synchronization-issue"></a>[Design Rate Limiter #2](case-studies/rate-limiter-2.md)
- <a name="desing-consistent-hashing"></a><a name="server-lookup-in-consistent-hashing"></a><a name="add-a-server-in-consistent-hashing"></a><a name="remove-a-server-in-consistent-hashing"></a><a name="virtual-nodes-in-consistent-hashing"></a><a name="redestribution-when-added-server-in-consistent-hashing"></a><a name="redestribution-when-removed-server-in-consistent-hashing"></a><a name="data-replication-in-consistent-hashing"></a>[Design Consistent hashing](case-studies/consistent-hashing.md)
- <a name="desing-a-key-value-store"></a><a name="data-partitioning-in-key-value-store"></a><a name="consistency-in-key-value-store"></a><a name="handling-temporary-failures-for-key-value-store"></a><a name="handling-permanent-failures-for-key-value-store"></a><a name="handling-data-center-outage-for-key-value-store"></a><a name="system-architecture-diagram-for-key-value-store"></a><a name="write-path-in-key-value-store"></a><a name="read-path-in-key-value-store"></a><a name="techniques-for-a-distributed-key-value-store"></a>[Design a key-value store](case-studies/key-value-store.md)
- <a name="desing-a-unique-id-generator-in-distributed-systems"></a><a name="establish-design-scope-for-unique-id-generator"></a><a name="requirements-for-unique-id-generator"></a><a name="multi-master-replication"></a><a name="uuid"></a><a name="ticket-server"></a><a name="twitter-snowflake-approach"></a>[Design a unique ID generator in distributed systems](case-studies/unique-id-generator.md)
- <a name="design-a-url-shortening-service-like-tinyurl"></a><a name="establish-design-scope-for-url-shortening-service"></a><a name="api-endpoints-for-url-shortening-service"></a><a name="url-redirecting-for-url-shortening-service"></a><a name="301-redirect-vs-302-redirect-for-url-shortening-service"></a><a name="hash-value-length-for-url-shortening-service"></a><a name="url-shortening-deep-dive"></a><a name="url-redirecting-deep-dive"></a>[Design a URL shortening service like TinyURL](case-studies/url-shortener.md)
- <a name="design-a-web-crawler"></a><a name="establish-design-scope-for-web-crawler"></a><a name="web-crawler-high-level-design"></a><a name="seed-urls-for-web-crawler"></a><a name="url-frontier-for-web-crawler"></a><a name="html-downloader-for-web-crawler"></a><a name="dns-resolver-for-web-crawler"></a><a name="content-parser-for-web-crawler"></a><a name="content-seen-for-web-crawler"></a><a name="content-storage-for-web-crawler"></a><a name="url-extractor-for-web-crawler"></a><a name="url-filter-for-web-crawler"></a><a name="url-seen-for-web-crawler"></a><a name="url-storage-for-web-crawler"></a><a name="web-crawler-workflow"></a><a name="dfs-vs-bfs-for-web-crawler"></a><a name="url-frontier-for-web-crawler-deep-dive"></a>[Design a web crawler](case-studies/web-crawler.md)
- <a name="design-a-notification-system-1"></a><a name="requirements-for-a-notification-service"></a><a name="high-level-architecture-for-a-notification-service"></a><a name="frontend-service-for-a-notification-service"></a><a name="metadata-service-for-a-notification-service"></a><a name="temporary-storage-for-a-notification-service"></a><a name="sender-service-for-a-notification-service"></a><a name="other-discussion-topics-for-a-notification-service"></a>[Design a notification system #1](case-studies/notification-system-1.md)
- <a name="design-a-notification-system-2"></a><a name="establish-design-scope-for-a-notification-system"></a><a name="types-of-notifications"></a><a name="ios-push-notification"></a><a name="android-push-notification"></a><a name="sms-notification"></a><a name="email-notification"></a><a name="high-level-design-of-a-notification-system"></a><a name="preventing-data-loss-in-a-notification-system"></a><a name="will-recipients-receive-a-notification-exactly-once-in-a-notification-system"></a><a name="notification-template-for-a-notification-system"></a><a name="notification-setting-for-a-notification-system"></a><a name="rate-limiting-for-a-notification-system"></a><a name="retry-mechanism-for-a-notification-system"></a><a name="security-in-push-notifications-for-a-notification-system"></a><a name="monitor-queued-notifications-for-a-notification-system"></a><a name="deep-dive-into-notification-system"></a>[Design a notification system #2](case-studies/notification-system-2.md)
- <a name="design-a-news-feed-system"></a><a name="establish-design-scope-for-a-news-feed-system"></a><a name="feed-publishing-api-for-a-news-feed-system"></a><a name="newsfeed-retrieval-api-for-a-news-feed-system"></a><a name="feed-publishing-deep-dive-for-a-news-feed-system"></a><a name="fanout-service-for-a-news-feed-system"></a><a name="fanout-on-write-for-a-news-feed-system"></a><a name="fanout-on-read-for-a-news-feed-system"></a><a name="newsfeed-retrieval-deep-dive-for-a-news-feed-system"></a>[Design a news feed system](case-studies/news-feed.md)
- <a name="design-a-chat-system"></a><a name="establish-design-scope-for-a-chat-system"></a><a name="techniques-are-used-to-simulate-a-server-initiated-connection"></a><a name="pooling-in-a-chat-system"></a><a name="long-polling-in-a-chat-system"></a><a name="websocket-in-a-chat-system"></a><a name="high-level-design-for-a-chat-system"></a><a name="adjusted-high-level-design-for-a-chat-system"></a><a name="storage-for-a-chat-system"></a><a name="message-table-for-1-on-1-chat-in-a-chat-system"></a><a name="message-table-for-group-chat-in-a-chat-system"></a><a name="service-discovery-for-a-chat-system"></a><a name="1-on-1-chat-flow-in-a-chat-system"></a><a name="message-synchronization-across-multiple-devices-in-a-chat-system"></a><a name="small-group-chat-flow-in-a-chat-system"></a><a name="user-login-flow-in-a-chat-system"></a><a name="user-logout-flow-in-a-chat-system"></a><a name="user-disconnection-flow-in-a-chat-system"></a><a name="online-status-fanout-in-a-chat-system"></a><a name="end-to-end-encryption-in-a-chat-system"></a>[Design a chat system](case-studies/chat-system.md)
- <a name="desing-a-search-autocomplete-system"></a><a name="what-is-a-search-autocomplete-system"></a><a name="establish-design-scope-for-a-search-autocomplete-system"></a><a name="requirements-for-a-search-autocomplete-system"></a><a name="trie-data-structure-for-a-search-autocomplete-system"></a><a name="data-gathering-service-for-a-search-autocomplete-system"></a><a name="analytics-logs-for-a-search-autocomplete-system"></a><a name="aggregators-for-a-search-autocomplete-system"></a><a name="aggregated-data-for-a-search-autocomplete-system"></a><a name="workers-for-a-search-autocomplete-system"></a><a name="trie-cache-for-a-search-autocomplete-system"></a><a name="trie-db-for-a-search-autocomplete-system"></a><a name="create-a-trie-for-a-search-autocomplete-system"></a><a name="update-a-trie-for-a-search-autocomplete-system"></a><a name="delete-a-trie-for-a-search-autocomplete-system"></a><a name="query-service-for-a-search-autocomplete-system"></a><a name="optimizations-for-query-service-for-a-search-autocomplete-system"></a><a name="scale-the-storage-tier-for-a-search-autocomplete-system"></a><a name="follow-up-questions-for-a-search-autocomplete-system"></a>[Design a search autocomplete system](case-studies/search-autocomplete.md)
- <a name="desing-video-sharing-service"></a><a name="establish-design-scope-for-a-video-sharing-service"></a><a name="video-uploading-flow-for-a-video-sharing-service"></a><a name="popular-streaming-protocols-for-a-video-sharing-service"></a><a name="pre-signed-upload-url-for-a-video-sharing-service"></a><a name="protect-videos-for-a-video-sharing-service"></a><a name="cost-saving-optimization-for-a-video-sharing-service"></a><a name="error-handling-for-a-video-sharing-service"></a>[Design video sharing service](case-studies/video-sharing.md)
- <a name="design-a-google-drive"></a><a name="establish-design-scope-for-a-google-drive"></a><a name="upload-a-file-to-google-drive"></a><a name="download-a-file-from-google-drive"></a><a name="sync-conflicts-for-a-google-drive"></a><a name="high-level-design-for-a-google-drive"></a><a name="block-servers-for-a-google-drive"></a><a name="metadata-database-for-a-google-drive"></a><a name="failure-handling-for-a-google-drive"></a>[Design a google drive](case-studies/google-drive.md)
- <a name="distributed-message-queue"></a><a name="distributed-message-queue-requirements"></a><a name="high-level-architecture-for-distributed-message-queue"></a><a name="vip-and-load-balancer-for-distributed-message-queue"></a><a name="frontend-service-for-distributed-message-queue"></a><a name="metadata-service-for-distributed-message-queue"></a><a name="backend-service-for-distributed-message-queue"></a><a name="other-discussion-topics-for-distributed-message-queue"></a>[Distributed Message Queue](case-studies/distributed-message-queue.md)
- <a name="design-a-distributed-cache-system"></a><a name="requirements-for-a-distributed-cache-system"></a><a name="how-to-organise-distributed-cache-system"></a><a name="choosing-a-cache-host-for-a-distributed-cache-system"></a><a name="maitaining-a-list-of-caches-for-a-distributed-cache-system"></a><a name="what-else-to-consider-for-a-distributed-cache-system"></a><a name="high-level-architecture-for-a-distributed-cache-system"></a>[Design a distributed cache system](case-studies/distributed-cache.md)
- <a name="top-k-problem-2"></a><a name="requirements-for-a-top-k-problem"></a><a name="single-host-solution-for-a-top-k-problem"></a><a name="multiple-hosts-solution-for-a-top-k-problem"></a><a name="count-min-sketch-for-a-top-k-problem"></a><a name="high-level-architecture-for-a-top-k-problem"></a><a name="data-flow-fast-path-for-a-top-k-problem"></a><a name="data-flow-slow-path-for-a-top-k-problem"></a><a name="map-reduce-jobs-for-a-top-k-problem"></a><a name="data-retrieval-for-a-top-k-problem"></a>[Top K Problem #2](case-studies/top-k.md)
- <a name="desing-a-system-to-count-videos-views"></a><a name="1-requirements-clarifications-for-a-system-to-count-videos-views"></a><a name="2-functional-requirements-api-for-a-system-to-count-videos-views"></a><a name="3-non-functional-requirements-for-a-system-to-count-videos-views"></a><a name="4-high-level-architecture-diagram-for-a-system-to-count-videos-views"></a><a name="5-define-data-model-for-a-system-to-count-videos-views"></a><a name="6-define-databases-for-a-system-to-count-videos-views"></a><a name="sql"></a><a name="nosql"></a><a name="how-to-store-data"></a><a name="7-processing-service-for-a-system-to-count-videos-views"></a><a name="8-design-diagram-for-data-ingestion-path-for-a-system-to-count-videos-views"></a><a name="9-design-diagram-for-data-retrival-path-for-a-system-to-count-videos-views"></a><a name="10-details-design-diagram-for-a-system-to-count-videos-views"></a><a name="11-technology-stack-for-a-system-to-count-videos-views"></a><a name="12-summary-for-a-system-to-count-videos-views"></a>[Design a system to count videos views](case-studies/video-view-counter.md)
- <a name="url-shortening-system-questions-about-system"></a>[URL shortening system questions about system](case-studies/url-shortener-questions.md)
- <a name="fraud-detection-system"></a><a name="functional-requirements"></a><a name="non-functional-requirements"></a><a name="key-actors"></a><a name="key-components"></a><a name="high-level-architecture"></a>[Fraud detection system](case-studies/fraud-detection.md)
- <a name="authentication-and-authorization-system"></a><a name="functional-requirements-1"></a><a name="non-functional-requirements-1"></a><a name="key-actors-1"></a><a name="key-components-1"></a><a name="high-level-architecture-1"></a>[Authentication and authorization system](case-studies/auth-system.md)
- <a name="monitoring-system"></a><a name="functional-requirements-2"></a><a name="non-functional-requirements-2"></a><a name="key-actors-2"></a><a name="key-components-2"></a><a name="high-level-architecture-2"></a>[Monitoring system](case-studies/monitoring-system.md)
- <a name="design-tictokinstagram-reels-system"></a>[Design TikTok/Instagram reels system](case-studies/tiktok-reels.md)
- <a name="design-tictok"></a><a name="requirements"></a><a name="design"></a>[Design TikTok](case-studies/tiktok.md)
- <a name="online-judge-for-coding-contests"></a>[Online Judge for coding contests](case-studies/online-judge.md)
- <a name="design-an-amazon-s3-or-object-storage"></a><a name="upload"></a><a name="download"></a>[Design an Amazon S3 or Object Storage](case-studies/object-storage.md)
- <a name="design-a-dropbox"></a>[Design a Dropbox](case-studies/dropbox.md)
- <a name="design-reddit-home-page-feed"></a><a name="non-functional-requirements-3"></a><a name="design-1"></a>[Design Reddit home page feed](case-studies/reddit-feed.md)
- <a name="design-parking-garage"></a><a name="requirements-1"></a><a name="api"></a><a name="data-types"></a><a name="design-2"></a>[Design Parking Garage](case-studies/parking-garage.md)
- <a name="design-facebook-messenger"></a><a name="requirements-2"></a><a name="design-3"></a>[Design Facebook Messenger](case-studies/facebook-messenger.md)
- <a name="design-instagram"></a><a name="requirements-3"></a><a name="data-types-1"></a><a name="design-4"></a>[Design Instagram](case-studies/instagram.md)
- <a name="design-amazon-kindle-payments"></a><a name="requirements-4"></a><a name="api-1"></a><a name="data-model-1"></a><a name="design-5"></a>[Design Amazon Kindle Payments](case-studies/kindle-payments.md)
- <a name="design-amazon-prime-video"></a><a name="requirements-5"></a><a name="design-6"></a>[Design Amazon Prime Video](case-studies/prime-video.md)
- <a name="downloading-user-data"></a><a name="design-7"></a>[Downloading User Data](case-studies/user-data-export.md)
- <a name="design-calendar-data-entities-mapping"></a><a name="functional-requirements-3"></a><a name="non-functional-requirements-4"></a><a name="data-base-design"></a>[Design Calendar data entities mapping](case-studies/calendar-data-model.md)
- <a name="twitter-api"></a>[Twitter API](case-studies/twitter-api.md)
- <a name="design-architecture-for-instagram-likes-and-comments"></a><a name="requirements-6"></a><a name="functional"></a><a name="need-to-implement"></a><a name="out-of-scope"></a><a name="non-functional"></a><a name="estimates"></a><a name="need-to-implement-1"></a><a name="out-of-scope-1"></a><a name="calculations"></a><a name="high-level-design-1"></a><a name="detailed-design"></a><a name="use-case-user-leaveremoveedit-the-comment-or-like-to-the-photo-or-video"></a><a name="rest-api"></a><a name="use-case-user-read-the-comments-or-likes-to-the-photo-or-video"></a><a name="rest-api-1"></a><a name="bottlenecks"></a><a name="spof"></a><a name="10x-raise-in-reading-and-writing"></a>[Design architecture for Instagram likes and comments](case-studies/instagram-likes-comments.md)
- <a name="design-instagram-2"></a>[Design Instagram #2](case-studies/instagram-2.md)
- <a name="instagram-stories-system"></a><a name="functional-requirements-4"></a><a name="non-functional-requirements-5"></a><a name="high-level-architecture-3"></a>[Instagram stories system](case-studies/instagram-stories.md)
- <a name="designing-google-docs"></a>[Designing Google Docs](case-studies/google-docs.md)
- <a name="microservices-design-patterns"></a><a name="strangler-fig-pattern"></a><a name="api-gateway-pattern"></a><a name="key-differences-between-api-gateway-and-load-balancer"></a><a name="load-balancer-before-api-gateway"></a><a name="load-balancer-after-api-gateway"></a><a name="backends-for-frontends-bff-pattern"></a><a name="service-discovery-pattern"></a><a name="circuit-breaker-pattern"></a><a name="bulkhead-pattern"></a><a name="retry-pattern"></a><a name="sidecar-pattern"></a><a name="saga-pattern"></a><a name="event-driven-pattern"></a><a name="cqrs-pattern"></a><a name="different-read-and-write-database"></a><a name="event-sourcing-1"></a>[Microservices design patterns](patterns/microservices.md)
- <a name="cloud-design-patterns"></a>[Cloud design patterns](patterns/cloud-design-patterns.md)
