<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Fundamentals](README.md) › CDN

<!-- END GENERATED: breadcrumb -->

# CDN

> [!NOTE]
> Source: the CDN slides are from Mikhail Smarshchok, System Design for Interviews and Beyond; the CDN definition follows Webopedia; the edge computing text is from the Cloudflare Learning Center, 'What is edge computing?'; the edge-server map and the request-flow figure are third-party (origin not identified).

![8.png](../images/system.design.8/8.png)

![cdn_cover.png](../images/system.design.1/cdn_cover.png)

- `CDN` is a system of distributed servers (network) that deliver webpages and other web content to a user based on the
  geographic locations of the user, the origin of the webpage, and a content delivery server.
- `Edge server` is a server that is located at the edge of the network and is responsible for caching content. It is
  usually located in a data center that is close to the user. The edge server caches content from the origin server and
  serves it to users when requested. The edge server can also serve static content directly to users without
  contacting the origin server. This reduces the load on the origin server and improves performance.
- `Origin server` is a server that stores the original, definitive versions of web pages and other files. It is usually
  located in a data center that is far from the user. The origin server receives requests from edge servers and
  fulfills them by sending the appropriate content.
- CDN works as a work-through cache. It caches the content from the origin server and serves it to the user. If the
  content is not in the cache, the CDN will `PULL` it from the origin server and cache it for future requests.

![9.png](../images/system.design.8/9.png)

## Principal scheme

- GeoDNS
- Load balancers
- Caching servers

![21.png](../images/system.design.8/21.png)

## Edge computing

- `Edge computing` is a networking philosophy focused on bringing computing as close to the source of data as possible
  in order to reduce latency and bandwidth use. In simpler terms, edge computing means running fewer processes in the
  cloud and moving those processes to local places, such as on a user’s computer, an IoT device, or an edge server.
  Bringing computation to the network’s edge minimizes the amount of long-distance communication that has to happen
  between a client and server.

![10.png](../images/system.design.8/10.png)

<!-- BEGIN GENERATED: nav -->

---

← [Networking](networking.md) · [Fundamentals](README.md) · [Security](security.md) →

<!-- END GENERATED: nav -->
