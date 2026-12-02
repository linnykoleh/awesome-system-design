<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Fundamentals](README.md) › DDoS attacks

<!-- END GENERATED: breadcrumb -->

# DDoS attacks

> [!NOTE]
> Source: the Slowloris description is from Wikipedia, "Slowloris (computer security)" ([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)); the NGINX protection list is from the NGINX blog post "Mitigating DDoS Attacks with NGINX and NGINX Plus". The other attack descriptions and all diagrams probably come from DDoS-vendor learning-center pages (not identified).

> DDoS - Distributed Denial of Service. DDoS is a type of DoS attack where multiple compromised systems are used to target a single system causing a Denial of Service (DoS) attack. In doing so, the attacker hopes to exhaust the target’s Internet bandwidth and RAM. The ultimate goal is to crash the target’s system and disrupt its business.

## Kinds Of DDoS Attacks

- Volume-based:
  - UDP flood
  - ICMP (ping) flood
- Application
  - HTTP flood
  - Slowloris
- Protocol
  - SYN flood
  - Ping of Death

## UDP flood

> User Datagram Protocol (UDP) floods attack random ports on a remote server with requests called UDP packets. The host checks the ports for the appropriate applications. When no application can be found, the system responds to every request with a “destination unreachable” packet. The resulting traffic can overwhelm the service.

![25.png](../images/system.design.8/25.png)

## ICMP (ping) flood

> An Internet Control Message Protocol (ICMP) flood sends ICMP echo request packets (pings) to a host. Pings are common requests used to measure the connectivity of two servers. When a ping is sent, the server quickly responds. In a ping flood, however, an attacker uses an extensive series of pings to exhaust the incoming and outgoing bandwidth of the targeted server.

![26.png](../images/system.design.8/26.png)

## DNS Amplification Attack

> In this attack an attacker sends requests to a DNS server with a spoofed IP address (the victim's), causing the DNS server to send large amounts of data to the victim’s real address.

![27.png](../images/system.design.8/27.png)

## HTTP flood

> An HTTP flood is a Layer 7 application attack that uses botnets, often referred to as a “zombie army.” In this type of attack, standard GET and POST requests flood a web server or application. The server is inundated with requests and may shut down. These attacks can be particularly difficult to detect because they appear as perfectly valid traffic.

![28.png](../images/system.design.8/28.png)

## Slowloris Attack

> Slowloris - attack tool invented by Robert "RSnake" Hansen which allows a single machine to take down another machine's web server with minimal bandwidth and side effects on unrelated services and ports. Slowloris tries to keep many connections to the target web server open and hold them open as long as possible. It accomplishes this by opening connections to the target web server and sending a partial request.
> 
> Periodically, it will send subsequent HTTP headers, adding to, but never completing the request. Affected servers will keep these connections open, filling their maximum concurrent connection pool, eventually denying additional connection attempts from clients.

![29.png](../images/system.design.8/29.png)

## SYN flood

> In a SYN flood attack, the attacker sends seemingly normal SYN requests to a server, which responds with a SYN-ACK (synchronized-acknowledgment) request. Typically, a client then sends back an ACK request, and a connection is made. In a SYN flood attack, the attacker does not respond with a final ACK. The server is left with a large number of unfinished SYN-ACK requests that burden the system.

![30.png](../images/system.design.8/30.png)

## Ping of Death Attack

> PoD is caused by an attacker deliberately sending an IP packet larger than the 65,536 bytes allowed by the IP protocol. Can be executed by running
> 
> ping -l 65610 somesite.com
> 
> Before 1997 many operating systems didn't know what to do when they received an oversized packet, so they froze, crashed, or rebooted.

## How to protect NGINX?

https://blog.nginx.org/blog/mitigating-ddos-attacks-with-nginx-and-nginx-plus

- Limit the Rate of Requests
- Limit the Number of Connections
- Closing Slow Connections
- Blacklist suspicious IP Addresses
- Whitelist trusted IP Addresses
- Use Cache to Smooth Traffic Spikes
- Block suspicious Requests

<!-- BEGIN GENERATED: nav -->

---

← [REST API example](rest-api.md) · [Fundamentals](README.md) · [Storage physics](storage-physics.md) →

<!-- END GENERATED: nav -->
