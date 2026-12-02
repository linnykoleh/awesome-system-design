<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › Solutions

<!-- END GENERATED: breadcrumb -->

# Solutions

Every solution follows the same template: requirements, estimates, core entities, API, data model, architecture and deep dives, with the full Excalidraw diagram and its editable source on each page.

These are classic system design interview questions, so public breakdowns of many of them exist elsewhere, for example on [Hello Interview](https://www.hellointerview.com/learn/system-design/in-a-hurry/introduction).

Earlier designs by the author: [Calendar data model](../case-studies/calendar-data-model.md), [Instagram likes and comments](../case-studies/instagram-likes-comments.md), [Instagram stories](../case-studies/instagram-stories.md).

## By category

<!-- BEGIN GENERATED: solutions-gallery -->

36 problems, grouped by the kind of system.

### Infrastructure & platform

<table>
<tr>
<td align="center" valign="top" width="33%"><a href="alert-notification-system.md"><img src="../excalidraw/thumbnails/alert-notification-system.jpg" width="240" alt="Alert Notification System diagram"></a><br><a href="alert-notification-system.md"><b>Alert Notification System</b></a><br><sub>message queue · deduplication / exactly-once · escalation policy / on-call scheduling</sub></td>
<td align="center" valign="top" width="33%"><a href="distributed-cache.md"><img src="../excalidraw/thumbnails/distributed-cache.jpg" width="240" alt="Distributed Cache diagram"></a><br><a href="distributed-cache.md"><b>Distributed Cache</b></a><br><sub>consistent hashing · LRU eviction (HashMap + linked list) · hot key replication with key suffixes</sub></td>
<td align="center" valign="top" width="33%"><a href="ip-access-control-gateway.md"><img src="../excalidraw/thumbnails/ip-access-control-gateway.jpg" width="240" alt="IP Access Control Gateway diagram"></a><br><a href="ip-access-control-gateway.md"><b>IP Access Control Gateway</b></a><br><sub>cache-aside cache · distributed lock · cache warming and refresh-ahead</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><a href="job-scheduler-service.md"><img src="../excalidraw/thumbnails/job-scheduler-service.jpg" width="240" alt="Job Scheduler diagram"></a><br><a href="job-scheduler-service.md"><b>Job Scheduler</b></a><br><sub>scheduler / delayed jobs · distributed lock · retries with backoff</sub></td>
<td align="center" valign="top" width="33%"><a href="payment-system.md"><img src="../excalidraw/thumbnails/payment-system.jpg" width="240" alt="Payment System diagram"></a><br><a href="payment-system.md"><b>Payment System</b></a><br><sub>change data capture (CDC) · third-party payment integration (webhooks) · reconciliation of timed-out transactions</sub></td>
<td align="center" valign="top" width="33%"><a href="rate-limiter.md"><img src="../excalidraw/thumbnails/rate-limiter.jpg" width="240" alt="Rate Limiter diagram"></a><br><a href="rate-limiter.md"><b>Rate Limiter</b></a><br><sub>rate limiting · consistent hashing · atomic read-modify-write with Lua scripts</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><a href="url-shortener.md"><img src="../excalidraw/thumbnails/url-shortener.jpg" width="240" alt="URL Shortener diagram"></a><br><a href="url-shortener.md"><b>URL Shortener</b></a><br><sub>global counter with base62 encoding · read-through cache (LRU) · read replicas</sub></td>
<td align="center" valign="top" width="33%"><a href="delete-users-data.md"><img src="../excalidraw/thumbnails/delete-users-data.jpg" width="240" alt="User Data Deletion Service diagram"></a><br><a href="delete-users-data.md"><b>User Data Deletion Service</b></a><br><sub>pub/sub · idempotency keys · data retention / deletion (GDPR)</sub></td>
<td align="center" valign="top" width="33%"><a href="web-crawler.md"><img src="../excalidraw/thumbnails/web-crawler.jpg" width="240" alt="Web Crawler diagram"></a><br><a href="web-crawler.md"><b>Web Crawler</b></a><br><sub>message queue · dead-letter queue · retries with backoff</sub></td>
</tr>
</table>

### Search & analytics

<table>
<tr>
<td align="center" valign="top" width="33%"><a href="ad-click-aggregator.md"><img src="../excalidraw/thumbnails/ad-click-aggregator.jpg" width="240" alt="Ad Click Aggregator diagram"></a><br><a href="ad-click-aggregator.md"><b>Ad Click Aggregator</b></a><br><sub>stream processing · batch processing (MapReduce) · deduplication / exactly-once</sub></td>
<td align="center" valign="top" width="33%"><a href="logging-system.md"><img src="../excalidraw/thumbnails/logging-system.jpg" width="240" alt="Distributed Logging System diagram"></a><br><a href="logging-system.md"><b>Distributed Logging System</b></a><br><sub>message queue · change data capture (CDC) · search index (inverted index)</sub></td>
<td align="center" valign="top" width="33%"><a href="metrics-monitoring.md"><img src="../excalidraw/thumbnails/metrics-monitoring.jpg" width="240" alt="Metrics Monitoring System diagram"></a><br><a href="metrics-monitoring.md"><b>Metrics Monitoring System</b></a><br><sub>time-series storage · stream processing · rollup / downsampling</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><a href="post-search.md"><img src="../excalidraw/thumbnails/post-search.jpg" width="240" alt="Post Search diagram"></a><br><a href="post-search.md"><b>Post Search</b></a><br><sub>search index (inverted index) · change data capture (CDC) · hot/cold storage tiering</sub></td>
<td align="center" valign="top" width="33%"><a href="top-k.md"><img src="../excalidraw/thumbnails/top-k.jpg" width="240" alt="Top K Most Viewed Videos diagram"></a><br><a href="top-k.md"><b>Top K Most Viewed Videos</b></a><br><sub>stream processing · sharding / partitioning · pre-aggregation by time window</sub></td>
<td align="center" valign="top" width="33%"><a href="yelp.md"><img src="../excalidraw/thumbnails/yelp.jpg" width="240" alt="Yelp diagram"></a><br><a href="yelp.md"><b>Yelp</b></a><br><sub>search index (inverted index) · geospatial index (geohash / quadtree) · read replicas</sub></td>
</tr>
</table>

### Social & content

<table>
<tr>
<td align="center" valign="top" width="33%"><a href="instagram.md"><img src="../excalidraw/thumbnails/instagram.jpg" width="240" alt="Instagram diagram"></a><br><a href="instagram.md"><b>Instagram</b></a><br><sub>fan-out on write · fan-out on read · pre-signed URLs</sub></td>
<td align="center" valign="top" width="33%"><a href="news-aggregator.md"><img src="../excalidraw/thumbnails/news-aggregator.jpg" width="240" alt="News Aggregator diagram"></a><br><a href="news-aggregator.md"><b>News Aggregator</b></a><br><sub>change data capture (CDC) · worker pool · cursor-based pagination</sub></td>
<td align="center" valign="top" width="33%"><a href="news-feed.md"><img src="../excalidraw/thumbnails/news-feed.jpg" width="240" alt="News Feed diagram"></a><br><a href="news-feed.md"><b>News Feed</b></a><br><sub>fan-out on write · fan-out on read · denormalization</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><a href="strava.md"><img src="../excalidraw/thumbnails/strava.jpg" width="240" alt="Strava diagram"></a><br><a href="strava.md"><b>Strava</b></a><br><sub>top-K / heap · client-side offline buffering and sync · client polling</sub></td>
<td align="center" valign="top" width="33%"><a href="tinder.md"><img src="../excalidraw/thumbnails/tinder.jpg" width="240" alt="Tinder diagram"></a><br><a href="tinder.md"><b>Tinder</b></a><br><sub>atomic match check in Redis · write-optimized store (Cassandra LSM) · search index (inverted index)</sub></td>
<td align="center" valign="top" width="33%"><a href="youtube.md"><img src="../excalidraw/thumbnails/youtube.jpg" width="240" alt="YouTube diagram"></a><br><a href="youtube.md"><b>YouTube</b></a><br><sub>pre-signed URLs · media transcoding pipeline · adaptive bitrate streaming (HLS/DASH)</sub></td>
</tr>
</table>

### Messaging & real-time

<table>
<tr>
<td align="center" valign="top" width="33%"><a href="chatgpt.md"><img src="../excalidraw/thumbnails/chatgpt.jpg" width="240" alt="ChatGPT diagram"></a><br><a href="chatgpt.md"><b>ChatGPT</b></a><br><sub>server-sent events (SSE) · LLM inference serving · Redis Streams token log (resumable stream)</sub></td>
<td align="center" valign="top" width="33%"><a href="messenger-group.md"><img src="../excalidraw/thumbnails/messenger-group.jpg" width="240" alt="Group Messenger diagram"></a><br><a href="messenger-group.md"><b>Group Messenger</b></a><br><sub>WebSockets · pub/sub · offline inbox</sub></td>
<td align="center" valign="top" width="33%"><a href="live-comments.md"><img src="../excalidraw/thumbnails/live-comments.jpg" width="240" alt="Live Comments diagram"></a><br><a href="live-comments.md"><b>Live Comments</b></a><br><sub>server-sent events (SSE) · pub/sub · sharding / partitioning</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><a href="messenger.md"><img src="../excalidraw/thumbnails/messenger.jpg" width="240" alt="Messenger diagram"></a><br><a href="messenger.md"><b>Messenger</b></a><br><sub>WebSockets · pub/sub · connection registry (user -&gt; server hash)</sub></td>
<td align="center" valign="top" width="33%"><a href="online-chess.md"><img src="../excalidraw/thumbnails/online-chess.jpg" width="240" alt="Online Chess diagram"></a><br><a href="online-chess.md"><b>Online Chess</b></a><br><sub>WebSockets · stateful authoritative game server · sorted-set ranking (Redis)</sub></td>
<td width="33%"></td>
</tr>
</table>

### Collaboration & files

<table>
<tr>
<td align="center" valign="top" width="33%"><a href="dropbox.md"><img src="../excalidraw/thumbnails/dropbox.jpg" width="240" alt="Dropbox diagram"></a><br><a href="dropbox.md"><b>Dropbox</b></a><br><sub>pre-signed URLs · chunked / multipart upload · event streaming (Kafka)</sub></td>
<td align="center" valign="top" width="33%"><a href="google-docs.md"><img src="../excalidraw/thumbnails/google-docs.jpg" width="240" alt="Google Docs diagram"></a><br><a href="google-docs.md"><b>Google Docs</b></a><br><sub>WebSockets · OT / CRDT · service discovery (ZooKeeper)</sub></td>
<td align="center" valign="top" width="33%"><a href="leetcode.md"><img src="../excalidraw/thumbnails/leetcode.jpg" width="240" alt="LeetCode diagram"></a><br><a href="leetcode.md"><b>LeetCode</b></a><br><sub>sandboxed code execution (containers) · message queue · sorted-set leaderboard (Redis)</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><a href="miro.md"><img src="../excalidraw/thumbnails/miro.jpg" width="240" alt="Miro diagram"></a><br><a href="miro.md"><b>Miro</b></a><br><sub>WebSockets · pub/sub · OT / CRDT</sub></td>
<td width="33%"></td>
<td width="33%"></td>
</tr>
</table>

### Marketplaces & booking

<table>
<tr>
<td align="center" valign="top" width="33%"><a href="local-delivery-service.md"><img src="../excalidraw/thumbnails/local-delivery-service.jpg" width="240" alt="Local Delivery Service diagram"></a><br><a href="local-delivery-service.md"><b>Local Delivery Service</b></a><br><sub>sharding / partitioning · read replicas · third-party travel-time API</sub></td>
<td align="center" valign="top" width="33%"><a href="mcdonalds.md"><img src="../excalidraw/thumbnails/mcdonalds.jpg" width="240" alt="McDonald&#x27;s Order Tracking diagram"></a><br><a href="mcdonalds.md"><b>McDonald&#x27;s Order Tracking</b></a><br><sub>transactional outbox · change data capture (CDC) · server-sent events (SSE)</sub></td>
<td align="center" valign="top" width="33%"><a href="online-auction.md"><img src="../excalidraw/thumbnails/online-auction.jpg" width="240" alt="Online Auction diagram"></a><br><a href="online-auction.md"><b>Online Auction</b></a><br><sub>event streaming (Kafka) · pessimistic locking · server-sent events (SSE)</sub></td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><a href="ticketmaster.md"><img src="../excalidraw/thumbnails/ticketmaster.jpg" width="240" alt="Ticketmaster diagram"></a><br><a href="ticketmaster.md"><b>Ticketmaster</b></a><br><sub>distributed lock · two-phase reservation (reserve -&gt; confirm) · virtual waiting queue</sub></td>
<td align="center" valign="top" width="33%"><a href="tutoring-marketplace.md"><img src="../excalidraw/thumbnails/tutoring-marketplace.jpg" width="240" alt="Tutoring Marketplace diagram"></a><br><a href="tutoring-marketplace.md"><b>Tutoring Marketplace</b></a><br><sub>two-phase reservation (reserve -&gt; confirm) · saga · transactional outbox</sub></td>
<td align="center" valign="top" width="33%"><a href="uber.md"><img src="../excalidraw/thumbnails/uber.jpg" width="240" alt="Uber diagram"></a><br><a href="uber.md"><b>Uber</b></a><br><sub>geospatial index (geohash / quadtree) · distributed lock · message queue</sub></td>
</tr>
</table>

<!-- END GENERATED: solutions-gallery -->

## Patterns → problems

<!-- BEGIN GENERATED: patterns-index -->

| Pattern | Used in | Solutions |
| --- | --- | --- |
| rate limiting | 35 | [Alert Notification System](alert-notification-system.md), [IP Access Control Gateway](ip-access-control-gateway.md), [Job Scheduler](job-scheduler-service.md), [Payment System](payment-system.md), [Rate Limiter](rate-limiter.md), [URL Shortener](url-shortener.md), [User Data Deletion Service](delete-users-data.md), [Web Crawler](web-crawler.md), [Ad Click Aggregator](ad-click-aggregator.md), [Distributed Logging System](logging-system.md), [Metrics Monitoring System](metrics-monitoring.md), [Post Search](post-search.md), [Top K Most Viewed Videos](top-k.md), [Yelp](yelp.md), [Instagram](instagram.md), [News Aggregator](news-aggregator.md), [News Feed](news-feed.md), [Strava](strava.md), [Tinder](tinder.md), [YouTube](youtube.md), [ChatGPT](chatgpt.md), [Group Messenger](messenger-group.md), [Live Comments](live-comments.md), [Messenger](messenger.md), [Online Chess](online-chess.md), [Dropbox](dropbox.md), [Google Docs](google-docs.md), [LeetCode](leetcode.md), [Miro](miro.md), [Local Delivery Service](local-delivery-service.md), [McDonald's Order Tracking](mcdonalds.md), [Online Auction](online-auction.md), [Ticketmaster](ticketmaster.md), [Tutoring Marketplace](tutoring-marketplace.md), [Uber](uber.md) |
| API gateway | 34 | [Alert Notification System](alert-notification-system.md), [IP Access Control Gateway](ip-access-control-gateway.md), [Job Scheduler](job-scheduler-service.md), [Payment System](payment-system.md), [Rate Limiter](rate-limiter.md), [URL Shortener](url-shortener.md), [User Data Deletion Service](delete-users-data.md), [Ad Click Aggregator](ad-click-aggregator.md), [Distributed Logging System](logging-system.md), [Metrics Monitoring System](metrics-monitoring.md), [Post Search](post-search.md), [Top K Most Viewed Videos](top-k.md), [Yelp](yelp.md), [Instagram](instagram.md), [News Aggregator](news-aggregator.md), [News Feed](news-feed.md), [Strava](strava.md), [Tinder](tinder.md), [YouTube](youtube.md), [ChatGPT](chatgpt.md), [Group Messenger](messenger-group.md), [Live Comments](live-comments.md), [Messenger](messenger.md), [Online Chess](online-chess.md), [Dropbox](dropbox.md), [Google Docs](google-docs.md), [LeetCode](leetcode.md), [Miro](miro.md), [Local Delivery Service](local-delivery-service.md), [McDonald's Order Tracking](mcdonalds.md), [Online Auction](online-auction.md), [Ticketmaster](ticketmaster.md), [Tutoring Marketplace](tutoring-marketplace.md), [Uber](uber.md) |
| authentication & authorization (JWT/OAuth) | 33 | [Alert Notification System](alert-notification-system.md), [IP Access Control Gateway](ip-access-control-gateway.md), [Job Scheduler](job-scheduler-service.md), [Payment System](payment-system.md), [Rate Limiter](rate-limiter.md), [User Data Deletion Service](delete-users-data.md), [Ad Click Aggregator](ad-click-aggregator.md), [Distributed Logging System](logging-system.md), [Metrics Monitoring System](metrics-monitoring.md), [Post Search](post-search.md), [Top K Most Viewed Videos](top-k.md), [Yelp](yelp.md), [Instagram](instagram.md), [News Aggregator](news-aggregator.md), [News Feed](news-feed.md), [Strava](strava.md), [Tinder](tinder.md), [YouTube](youtube.md), [ChatGPT](chatgpt.md), [Group Messenger](messenger-group.md), [Live Comments](live-comments.md), [Messenger](messenger.md), [Online Chess](online-chess.md), [Dropbox](dropbox.md), [Google Docs](google-docs.md), [LeetCode](leetcode.md), [Miro](miro.md), [Local Delivery Service](local-delivery-service.md), [McDonald's Order Tracking](mcdonalds.md), [Online Auction](online-auction.md), [Ticketmaster](ticketmaster.md), [Tutoring Marketplace](tutoring-marketplace.md), [Uber](uber.md) |
| load balancer | 33 | [Alert Notification System](alert-notification-system.md), [IP Access Control Gateway](ip-access-control-gateway.md), [Job Scheduler](job-scheduler-service.md), [Payment System](payment-system.md), [Rate Limiter](rate-limiter.md), [URL Shortener](url-shortener.md), [User Data Deletion Service](delete-users-data.md), [Ad Click Aggregator](ad-click-aggregator.md), [Distributed Logging System](logging-system.md), [Metrics Monitoring System](metrics-monitoring.md), [Post Search](post-search.md), [Top K Most Viewed Videos](top-k.md), [Yelp](yelp.md), [Instagram](instagram.md), [News Aggregator](news-aggregator.md), [News Feed](news-feed.md), [Strava](strava.md), [Tinder](tinder.md), [YouTube](youtube.md), [ChatGPT](chatgpt.md), [Group Messenger](messenger-group.md), [Live Comments](live-comments.md), [Messenger](messenger.md), [Online Chess](online-chess.md), [Dropbox](dropbox.md), [Google Docs](google-docs.md), [LeetCode](leetcode.md), [Miro](miro.md), [Local Delivery Service](local-delivery-service.md), [McDonald's Order Tracking](mcdonalds.md), [Online Auction](online-auction.md), [Tutoring Marketplace](tutoring-marketplace.md), [Uber](uber.md) |
| sharding / partitioning | 17 | [Alert Notification System](alert-notification-system.md), [Distributed Cache](distributed-cache.md), [Payment System](payment-system.md), [Rate Limiter](rate-limiter.md), [URL Shortener](url-shortener.md), [Web Crawler](web-crawler.md), [Ad Click Aggregator](ad-click-aggregator.md), [Post Search](post-search.md), [Top K Most Viewed Videos](top-k.md), [Instagram](instagram.md), [News Aggregator](news-aggregator.md), [Live Comments](live-comments.md), [Dropbox](dropbox.md), [Local Delivery Service](local-delivery-service.md), [Online Auction](online-auction.md), [Tutoring Marketplace](tutoring-marketplace.md), [Uber](uber.md) |
| object storage | 14 | [Payment System](payment-system.md), [Web Crawler](web-crawler.md), [Ad Click Aggregator](ad-click-aggregator.md), [Post Search](post-search.md), [Instagram](instagram.md), [News Aggregator](news-aggregator.md), [Strava](strava.md), [YouTube](youtube.md), [Group Messenger](messenger-group.md), [Messenger](messenger.md), [Dropbox](dropbox.md), [Google Docs](google-docs.md), [Miro](miro.md), [Tutoring Marketplace](tutoring-marketplace.md) |
| message queue | 13 | [Alert Notification System](alert-notification-system.md), [Job Scheduler](job-scheduler-service.md), [User Data Deletion Service](delete-users-data.md), [Web Crawler](web-crawler.md), [Distributed Logging System](logging-system.md), [Instagram](instagram.md), [News Aggregator](news-aggregator.md), [News Feed](news-feed.md), [YouTube](youtube.md), [ChatGPT](chatgpt.md), [LeetCode](leetcode.md), [Online Auction](online-auction.md), [Uber](uber.md) |
| scheduler / delayed jobs | 11 | [Alert Notification System](alert-notification-system.md), [Distributed Cache](distributed-cache.md), [Job Scheduler](job-scheduler-service.md), [Ad Click Aggregator](ad-click-aggregator.md), [Metrics Monitoring System](metrics-monitoring.md), [Top K Most Viewed Videos](top-k.md), [News Aggregator](news-aggregator.md), [Tinder](tinder.md), [Group Messenger](messenger-group.md), [Messenger](messenger.md), [Tutoring Marketplace](tutoring-marketplace.md) |
| change data capture (CDC) | 10 | [Alert Notification System](alert-notification-system.md), [Payment System](payment-system.md), [Distributed Logging System](logging-system.md), [Post Search](post-search.md), [Yelp](yelp.md), [News Aggregator](news-aggregator.md), [Tinder](tinder.md), [McDonald's Order Tracking](mcdonalds.md), [Ticketmaster](ticketmaster.md), [Tutoring Marketplace](tutoring-marketplace.md) |
| event streaming (Kafka) | 10 | [Payment System](payment-system.md), [Ad Click Aggregator](ad-click-aggregator.md), [Metrics Monitoring System](metrics-monitoring.md), [Post Search](post-search.md), [Top K Most Viewed Videos](top-k.md), [Dropbox](dropbox.md), [Miro](miro.md), [McDonald's Order Tracking](mcdonalds.md), [Online Auction](online-auction.md), [Tutoring Marketplace](tutoring-marketplace.md) |
| worker pool | 10 | [Job Scheduler](job-scheduler-service.md), [Web Crawler](web-crawler.md), [Instagram](instagram.md), [News Aggregator](news-aggregator.md), [News Feed](news-feed.md), [ChatGPT](chatgpt.md), [Online Chess](online-chess.md), [LeetCode](leetcode.md), [Miro](miro.md), [McDonald's Order Tracking](mcdonalds.md) |
| CDN | 9 | [URL Shortener](url-shortener.md), [Post Search](post-search.md), [Instagram](instagram.md), [News Aggregator](news-aggregator.md), [News Feed](news-feed.md), [YouTube](youtube.md), [Miro](miro.md), [Ticketmaster](ticketmaster.md), [Tutoring Marketplace](tutoring-marketplace.md) |
| pub/sub | 8 | [User Data Deletion Service](delete-users-data.md), [Group Messenger](messenger-group.md), [Live Comments](live-comments.md), [Messenger](messenger.md), [Online Chess](online-chess.md), [Miro](miro.md), [McDonald's Order Tracking](mcdonalds.md), [Online Auction](online-auction.md) |
| WebSockets | 8 | [News Aggregator](news-aggregator.md), [Group Messenger](messenger-group.md), [Messenger](messenger.md), [Online Chess](online-chess.md), [Google Docs](google-docs.md), [Miro](miro.md), [Ticketmaster](ticketmaster.md), [Tutoring Marketplace](tutoring-marketplace.md) |
| pre-signed URLs | 7 | [Instagram](instagram.md), [YouTube](youtube.md), [Group Messenger](messenger-group.md), [Messenger](messenger.md), [Dropbox](dropbox.md), [Miro](miro.md), [Tutoring Marketplace](tutoring-marketplace.md) |
| chunked / multipart upload | 6 | [Instagram](instagram.md), [YouTube](youtube.md), [Group Messenger](messenger-group.md), [Messenger](messenger.md), [Dropbox](dropbox.md), [Miro](miro.md) |
| read replicas | 6 | [Distributed Cache](distributed-cache.md), [URL Shortener](url-shortener.md), [Yelp](yelp.md), [News Aggregator](news-aggregator.md), [Local Delivery Service](local-delivery-service.md), [Tutoring Marketplace](tutoring-marketplace.md) |
| search index (inverted index) | 6 | [Distributed Logging System](logging-system.md), [Post Search](post-search.md), [Yelp](yelp.md), [Tinder](tinder.md), [Ticketmaster](ticketmaster.md), [Tutoring Marketplace](tutoring-marketplace.md) |
| cache-aside cache | 5 | [IP Access Control Gateway](ip-access-control-gateway.md), [Distributed Logging System](logging-system.md), [Post Search](post-search.md), [Ticketmaster](ticketmaster.md), [Tutoring Marketplace](tutoring-marketplace.md) |
| server-sent events (SSE) | 5 | [ChatGPT](chatgpt.md), [Live Comments](live-comments.md), [McDonald's Order Tracking](mcdonalds.md), [Online Auction](online-auction.md), [Ticketmaster](ticketmaster.md) |
| data retention / deletion (GDPR) | 4 | [User Data Deletion Service](delete-users-data.md), [Distributed Logging System](logging-system.md), [Group Messenger](messenger-group.md), [Messenger](messenger.md) |
| deduplication / exactly-once | 4 | [Alert Notification System](alert-notification-system.md), [Job Scheduler](job-scheduler-service.md), [Web Crawler](web-crawler.md), [Ad Click Aggregator](ad-click-aggregator.md) |
| distributed lock | 4 | [IP Access Control Gateway](ip-access-control-gateway.md), [Job Scheduler](job-scheduler-service.md), [Ticketmaster](ticketmaster.md), [Uber](uber.md) |
| third-party payment integration (webhooks) | 4 | [Payment System](payment-system.md), [McDonald's Order Tracking](mcdonalds.md), [Ticketmaster](ticketmaster.md), [Tutoring Marketplace](tutoring-marketplace.md) |
| consistent hashing | 3 | [Distributed Cache](distributed-cache.md), [Rate Limiter](rate-limiter.md), [News Aggregator](news-aggregator.md) |
| dead-letter queue | 3 | [Alert Notification System](alert-notification-system.md), [Job Scheduler](job-scheduler-service.md), [Web Crawler](web-crawler.md) |
| denormalization | 3 | [Yelp](yelp.md), [News Feed](news-feed.md), [Online Auction](online-auction.md) |
| idempotency keys | 3 | [Job Scheduler](job-scheduler-service.md), [User Data Deletion Service](delete-users-data.md), [Tutoring Marketplace](tutoring-marketplace.md) |
| presence / heartbeats | 3 | [Group Messenger](messenger-group.md), [Messenger](messenger.md), [Tutoring Marketplace](tutoring-marketplace.md) |
| replication & failover | 3 | [Distributed Cache](distributed-cache.md), [IP Access Control Gateway](ip-access-control-gateway.md), [News Aggregator](news-aggregator.md) |
| sticky sessions | 3 | [Group Messenger](messenger-group.md), [Google Docs](google-docs.md), [Miro](miro.md) |
| stream processing | 3 | [Ad Click Aggregator](ad-click-aggregator.md), [Metrics Monitoring System](metrics-monitoring.md), [Top K Most Viewed Videos](top-k.md) |
| client polling | 2 | [Strava](strava.md), [LeetCode](leetcode.md) |
| fan-out on read | 2 | [Instagram](instagram.md), [News Feed](news-feed.md) |
| fan-out on write | 2 | [Instagram](instagram.md), [News Feed](news-feed.md) |
| geospatial index (geohash / quadtree) | 2 | [Yelp](yelp.md), [Uber](uber.md) |
| media transcoding pipeline | 2 | [Instagram](instagram.md), [YouTube](youtube.md) |
| OT / CRDT | 2 | [Google Docs](google-docs.md), [Miro](miro.md) |
| retries with backoff | 2 | [Job Scheduler](job-scheduler-service.md), [Web Crawler](web-crawler.md) |
| saga | 2 | [Tinder](tinder.md), [Tutoring Marketplace](tutoring-marketplace.md) |
| transactional outbox | 2 | [McDonald's Order Tracking](mcdonalds.md), [Tutoring Marketplace](tutoring-marketplace.md) |
| two-phase reservation (reserve -> confirm) | 2 | [Ticketmaster](ticketmaster.md), [Tutoring Marketplace](tutoring-marketplace.md) |
| write batching | 2 | [Distributed Cache](distributed-cache.md), [Post Search](post-search.md) |

<details>
<summary>Patterns used by a single solution (61)</summary>

| Pattern | Used in | Solutions |
| --- | --- | --- |
| adaptive bitrate streaming (HLS/DASH) | 1 | [YouTube](youtube.md) |
| atomic claim of queued requests (Redis) | 1 | [Online Chess](online-chess.md) |
| atomic match check in Redis | 1 | [Tinder](tinder.md) |
| atomic read-modify-write with Lua scripts | 1 | [Rate Limiter](rate-limiter.md) |
| batch processing (MapReduce) | 1 | [Ad Click Aggregator](ad-click-aggregator.md) |
| cache stampede protection | 1 | [Tutoring Marketplace](tutoring-marketplace.md) |
| cache warming and refresh-ahead | 1 | [IP Access Control Gateway](ip-access-control-gateway.md) |
| client-side batching agent | 1 | [Metrics Monitoring System](metrics-monitoring.md) |
| client-side connection pooling | 1 | [Distributed Cache](distributed-cache.md) |
| client-side offline buffering and sync | 1 | [Strava](strava.md) |
| comment cache with TTL | 1 | [Live Comments](live-comments.md) |
| connection registry (user -> server hash) | 1 | [Messenger](messenger.md) |
| crawl depth limit (crawler traps) | 1 | [Web Crawler](web-crawler.md) |
| cursor-based pagination | 1 | [News Aggregator](news-aggregator.md) |
| distributed configuration (Zookeeper/etcd) | 1 | [Rate Limiter](rate-limiter.md) |
| DNS caching | 1 | [Web Crawler](web-crawler.md) |
| escalation policy / on-call scheduling | 1 | [Alert Notification System](alert-notification-system.md) |
| global counter with base62 encoding | 1 | [URL Shortener](url-shortener.md) |
| gossip-based peer-to-peer replication | 1 | [Distributed Cache](distributed-cache.md) |
| hot key replication with key suffixes | 1 | [Distributed Cache](distributed-cache.md) |
| hot/cold storage tiering | 1 | [Post Search](post-search.md) |
| hot/warm/cold storage tiering | 1 | [Strava](strava.md) |
| IFrame + asymmetric encryption for card data | 1 | [Payment System](payment-system.md) |
| immutable audit log | 1 | [Payment System](payment-system.md) |
| in-service cache of distribution centers | 1 | [Local Delivery Service](local-delivery-service.md) |
| inbox table for offline delivery | 1 | [Messenger](messenger.md) |
| LLM inference serving | 1 | [ChatGPT](chatgpt.md) |
| long polling | 1 | [McDonald's Order Tracking](mcdonalds.md) |
| LRU eviction (HashMap + linked list) | 1 | [Distributed Cache](distributed-cache.md) |
| materialized time slots | 1 | [Tutoring Marketplace](tutoring-marketplace.md) |
| observability (metrics, logs, alerts) | 1 | [Metrics Monitoring System](metrics-monitoring.md) |
| offline inbox | 1 | [Group Messenger](messenger-group.md) |
| optimistic concurrency control | 1 | [Tutoring Marketplace](tutoring-marketplace.md) |
| periodic aggregation job | 1 | [Strava](strava.md) |
| pessimistic locking | 1 | [Online Auction](online-auction.md) |
| pre-aggregation by time window | 1 | [Top K Most Viewed Videos](top-k.md) |
| precomputed results cache (nightly) | 1 | [Tinder](tinder.md) |
| precomputed results cache (Redis, TTL) | 1 | [Top K Most Viewed Videos](top-k.md) |
| priority / tier-aware queue | 1 | [ChatGPT](chatgpt.md) |
| push notifications (APN, Firebase) | 1 | [Uber](uber.md) |
| push notifications (APNs/FCM) | 1 | [Tinder](tinder.md) |
| query response cache (Redis) | 1 | [Metrics Monitoring System](metrics-monitoring.md) |
| read-through cache (LRU) | 1 | [URL Shortener](url-shortener.md) |
| reconciliation of timed-out transactions | 1 | [Payment System](payment-system.md) |
| Redis Streams token log (resumable stream) | 1 | [ChatGPT](chatgpt.md) |
| request signing (HMAC-SHA256) | 1 | [Payment System](payment-system.md) |
| rollup / downsampling | 1 | [Metrics Monitoring System](metrics-monitoring.md) |
| sandboxed code execution (containers) | 1 | [LeetCode](leetcode.md) |
| service discovery (ZooKeeper) | 1 | [Google Docs](google-docs.md) |
| soft delete | 1 | [User Data Deletion Service](delete-users-data.md) |
| sorted-set leaderboard (Redis) | 1 | [LeetCode](leetcode.md) |
| sorted-set ranking (Redis) | 1 | [Online Chess](online-chess.md) |
| stateful authoritative game server | 1 | [Online Chess](online-chess.md) |
| third-party travel-time API | 1 | [Local Delivery Service](local-delivery-service.md) |
| time-series storage | 1 | [Metrics Monitoring System](metrics-monitoring.md) |
| top-K / heap | 1 | [Strava](strava.md) |
| TTL expiration | 1 | [Distributed Cache](distributed-cache.md) |
| unique database constraint | 1 | [Yelp](yelp.md) |
| virtual waiting queue | 1 | [Ticketmaster](ticketmaster.md) |
| WebRTC via third-party SFU | 1 | [Tutoring Marketplace](tutoring-marketplace.md) |
| write-optimized store (Cassandra LSM) | 1 | [Tinder](tinder.md) |

</details>

<!-- END GENERATED: patterns-index -->
