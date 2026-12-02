<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Fundamentals](README.md) › Proxies and load balancing

<!-- END GENERATED: breadcrumb -->

# Proxies and load balancing

> [!NOTE]
> Source: the L4/L7 load balancer sections are from Hello Interview, Networking Essentials; the proxy illustration is from TechTarget; the load balancing methods image is from DNSstuff (SolarWinds); the multi-tier load balancer diagram is from DesignGurus, Grokking the System Design Interview; the second proxy diagram is probably from DesignGurus; the service discovery slide is from Mikhail Smarshchok, System Design for Interviews and Beyond; the proxy and load balancing strategy paragraphs come from third-party articles (origin not identified).

## Proxies

### Forward Proxy and Reverse Proxy

- `Forward proxy` and a reverse proxy are two types of proxies used to provide additional security, anonymity, and
  caching for web traffic. A forward proxy acts as an intermediary between clients and servers on the Internet. When a
  client requests a web page or other resources from a server, the request is first sent to the forward proxy. The
  forward proxy then retrieves the requested content on behalf of the client and returns it to the client. This can
  provide additional security and privacy for clients by hiding their IP addresses and location information from the
  server. Forward proxies are often used in corporate networks to control access to the Internet and to improve
  performance by caching frequently accessed content. `forward proxy` is used to provide security and caching for client
  requests
- `Reverse proxy`, on the other hand, sits between the client and the server, intercepting requests from the client
  and forwarding them to the appropriate server. The client believes it is communicating directly with the server, but
  in reality, it is communicating with the reverse proxy. The reverse proxy can provide additional security by filtering
  requests and blocking malicious traffic. It can also improve performance by caching frequently accessed content and
  distributing traffic across multiple servers. `reverse proxy` is used to provide security, load balancing, and caching
  for server requests.

![forward_proxy_vs_reverse_proxy-f_mobile.png](../images/system.design.1/forward_proxy_vs_reverse_proxy-f_mobile.png)

![8.png](../images/system.design.10/8.png)

### Service discovery

![29.png](../images/system.design.7/29.png)

![7.png](../images/system.design.10/7.png)

### Load Balancing strategies

- **Round Robin** - The simplest load balancing method. The load balancer cycles through the available servers, and
  each server handles an equal number of requests. If one of the servers goes down, the load balancer stops sending
  requests to that server.
- **Least Connections** - Each server is assigned a number of current connections. When a new request comes in, the
  load balancer sends it to the server with the fewest connections. This method works well if the work each server does
  is roughly the same. If one server is handling twice as many connections as the others, it will get twice as many
  new requests as the others. This will quickly overload the server.
- **IP Hash** - Each request from a client is always sent to the same server. This is based on the client's IP
  address. If a server goes down, the load balancer will send requests from that server's IP address to the remaining
  servers, which could overload those servers. If a new server is added, the load balancer may send some requests from
  existing servers to the new server, which would cause a performance hit.
- **Weighted Round Robin** - Similar to round robin, but some servers are weighted more heavily than others. This
  allows you to balance the load between servers based on their capabilities. For example, you might have one
  powerful server and three smaller servers. You could set the weights so that the powerful server handles 60% of
  the requests and each of the smaller servers handles 20%.
- **Least Response Time** - Each server is assigned an estimated average response time. When a new request comes in,
  the load balancer sends it to the server with the lowest average response time. This method works well if the work
  each server does is roughly the same. If one server is much faster or slower than the others, this method will not
  work well.

![the-five-most-common-balancing-methods.jpg](../images/system.design.1/the-five-most-common-balancing-methods.jpg)

### L4 Load Balancer

- Layer 4 load balancers operate at the transport layer (TCP/UDP). They make routing decisions based on network information like IP addresses and ports, without looking at the actual content of the packets. 
- The effect of a L4 load balancer is as-if you randomly selected a backend server and assumed that TCP connections were established directly between the client and that server — this mental model is not far off.
- Key characteristics of L4 load balancers:
  - Maintain persistent TCP connections between client and server.
  - Fast and efficient due to minimal packet inspection.
  - Cannot make routing decisions based on application data.
  - Typically used when raw performance is the priority.
- For example, if a client establishes a TCP connection through an L4 load balancer, that same server will handle all subsequent requests within that TCP session. 
- This makes L4 load balancers particularly well-suited for protocols that require persistent connections, like WebSocket connections. 
- At a conceptual level, it's as if we have a direct TCP connection between client and server which we can use to communicate at higher layers.

### L7 Load Balancer

- Layer 7 load balancers operate at the application layer, understanding protocols like HTTP. 
- They can examine the actual content of each request and make more intelligent routing decisions.
- Key characteristics of L7 load balancers:
  - Terminate incoming connections and create new ones to backend servers.
  - Can route based on request content (URL, headers, cookies, etc.).
  - More CPU-intensive due to packet inspection.
  - Provide more flexibility and features.
  - Better suited for HTTP-based traffic.
- For example, an L7 load balancer could route all API requests to one set of servers while sending web page requests to another (providing similar functionality to an API Gateway), or it could ensure that all requests from a specific user go to the same server based on a cookie. 
- The underlying TCP connection that's made to your server via an L7 load balancer is not all that relevant! It's just a way for the load balancer to forward L7 requests, like HTTP, to your server.
0 While L7 load balancers can help us to not have to worry about lower-level details like TCP connections, we aren't able to ignore the connection-level reality if we want persistent connections to consistent servers.

<!-- BEGIN GENERATED: nav -->

---

← [Security](security.md) · [Fundamentals](README.md) · [Consistent Hashing](consistent-hashing.md) →

<!-- END GENERATED: nav -->
