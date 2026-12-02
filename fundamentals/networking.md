<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Fundamentals](README.md) › Networking

<!-- END GENERATED: breadcrumb -->

# Networking

> [!NOTE]
> Source: the TCP, UDP, HTTP, socket, I/O-model and DNS slides are from Mikhail Smarshchok, System Design for Interviews and Beyond; the DNS bottleneck notes come from Hello Interview's Web Crawler breakdown; the Nginx config is based on laradock ([MIT License](https://github.com/laradock/laradock/blob/master/LICENSE)); the DNS resolution figure is from the AWS Route 53 docs; the protocols infographic is by Ibrahim Khalid (LinkedIn); the web-server chart is from BuiltWith; the TCP/UDP and OSI images are third-party (origin not identified).

## Web Servers

- A web server is a software application or a hardware device that caches static content and proxies dynamic content to application servers.
- It listens for requests on a specific port (usually port 80 for HTTP or 443 for HTTPS) and responds with the requested content.

https://trends.builtwith.com/web-server

![8.png](../images/system.design.6/8.png)

### Webservers in High Load

- `Handling High Traffic`: In high-load applications, web servers must efficiently handle a large number of concurrent requests without significant delays or downtime.
- `Scalability`: Web servers should be scalable, meaning they can handle increasing loads by adding resources (such as memory, CPU, or additional servers) without requiring significant changes to the architecture.
- `Performance Optimization`: High-load applications often require optimizations such as `caching`, `load balancing`, and `content compression` to ensure that the web server can handle the traffic without compromising on performance.

### Nginx

- Load balancer
- Web server
- Cache server
- Static content server
- No dynamic content handling
- Compression (_this is very useful because the internet is slow but the CPU is fast_)

```nginx configuration
user www-data;
worker_processes 4;
pid /run/nginx.pid;
daemon off;

events {
  worker_connections  2048;
  multi_accept on;
  use epoll;
}

http {
  server_tokens off;
  sendfile on;
  tcp_nopush on;
  tcp_nodelay on;
  keepalive_timeout 15;
  types_hash_max_size 2048;
  client_max_body_size 20M;
  include /etc/nginx/mime.types;
  default_type application/octet-stream;
  access_log /dev/stdout;
  error_log /dev/stderr;
  gzip on;
  gzip_disable "msie6";
  gzip_comp_level 5;
  gzip_min_length 256;
  gzip_proxied any;
  gzip_vary on;

  gzip_types
  application/atom+xml
  application/javascript
  application/json
  application/rss+xml
  application/vnd.ms-fontobject
  application/x-font-ttf
  application/x-web-app-manifest+json
  application/xhtml+xml
  application/xml
  font/opentype
  image/svg+xml
  image/x-icon
  text/css
  text/plain
  text/x-component;
  
  ssl_protocols TLSv1.2 TLSv1.3;
  ssl_ciphers 'ECDHE-ECDSA-CHACHA20-POLY1305:ECDHE-RSA-CHACHA20-POLY1305:ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256:ECDHE-ECDSA-AES256-GCM-SHA384:ECDHE-RSA-AES256-GCM-SHA384:DHE-RSA-AES128-GCM-SHA256:DHE-RSA-AES256-GCM-SHA384:ECDHE-ECDSA-AES128-SHA256:ECDHE-RSA-AES128-SHA256:ECDHE-ECDSA-AES128-SHA:ECDHE-RSA-AES256-SHA384:ECDHE-RSA-AES128-SHA:ECDHE-ECDSA-AES256-SHA384:ECDHE-ECDSA-AES256-SHA:ECDHE-RSA-AES256-SHA:DHE-RSA-AES128-SHA256:DHE-RSA-AES128-SHA:DHE-RSA-AES256-SHA256:DHE-RSA-AES256-SHA:ECDHE-ECDSA-DES-CBC3-SHA:ECDHE-RSA-DES-CBC3-SHA:EDH-RSA-DES-CBC3-SHA:AES128-GCM-SHA256:AES256-GCM-SHA384:AES128-SHA256:AES256-SHA256:AES128-SHA:AES256-SHA:DES-CBC3-SHA:!DSS';
  
  include /etc/nginx/conf.d/*.conf;
  include /etc/nginx/sites-available/*.conf;
  open_file_cache off; 
  charset UTF-8;
}
```

- Examples:
  - https://github.com/linnykoleh/nginx
  - https://github.com/laradock/laradock/tree/master/nginx
  - https://medium.com/@jituboss/nginx-and-php-fpm-optimization-for-high-traffic-web-applications-f790bf1b30fb


## TCP vs UDP vs HTTP

### TCP

- `TCP` is a connection-oriented protocol, which means that before data can be transferred, two computers must first
  establish a connection.
    - Reliable
    - Connection-oriented
    - Slow
    - Used for HTTP, emails, file transfers, SSH.

![6.png](../images/system.design.8/6.png)

![24.png](../images/system.design.6/24.png)

### UDP

- `UDP` is a connectionless protocol, which means that data can be transferred as soon as you have the IP address and
  port number of the destination computer.
    - Unreliable
    - Connectionless
    - Fast
    - Used for DNS, streaming, video, online gaming.

![25.png](../images/system.design.6/25.png)

### TCP vs UDP

![Graphic-UDP-Vs-TCP-Diagram_1150x685-700x417.png](../images/system.design.1/Graphic-UDP-Vs-TCP-Diagram_1150x685-700x417.png)

![table-tcp-udp.png](../images/system.design.1/table-tcp-udp.png)

### HTTP

![26.png](../images/system.design.6/26.png)

![27.png](../images/system.design.6/27.png)

## Blocking vs non-blocking I/O

### Sockets

![28.png](../images/system.design.6/28.png)

### Connection

![29.png](../images/system.design.6/29.png)

### Blocking/Non blocking sockets

![30.png](../images/system.design.6/30.png)

### Thread per connection vs Thread per request vs Event loop

![31.png](../images/system.design.6/31.png)

[Spring WebFlux Internals: How Netty’s Event Loop & Threads Power Reactive Apps](https://medium.com/@gourav20056/spring-webflux-internals-how-nettys-event-loop-threads-power-reactive-apps-4698c144ef68)

![32.png](../images/system.design.6/32.png)

## Network protocols

![1696882344725.gif](../images/system.design.3/1696882344725.gif)

## OSI Model

![original-seven-layers-of-osi-model-1627523878-JYjV8oybcC.png](../images/system.design.1/original-seven-layers-of-osi-model-1627523878-JYjV8oybcC.png)

## DNS

![dns.png](../images/system.design.1/dns.png)

![dns.png](../images/system.design.3/dns.png)

![26.png](../images/system.design.7/26.png)

![27.png](../images/system.design.7/27.png)

- DNS is one potential bottleneck that is often overlooked. 
- If we're using a 3rd party DNS provider, we'll want to make sure they can handle the load. 
- Most 3rd party providers have rate limits that can be increased by throwing money at them. 
- While this is certainly an option, especially given our time constraints, it's worth considering other optimizations:
  - `DNS caching`: We can cache DNS lookups in our crawlers to reduce the number of DNS requests we need to make. This way all URLs to the same domain will reuse the same DNS lookup.
  - `Multiple DNS providers`: We can use multiple DNS providers and round-robin between them. This can help distribute the load across multiple providers and reduce the risk of hitting rate limits.
- `ISP` - internet service provider

![28.png](../images/system.design.7/28.png)

<!-- BEGIN GENERATED: nav -->

---

[Fundamentals](README.md) · [CDN](cdn.md) →

<!-- END GENERATED: nav -->
