<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Fundamentals](README.md) › Monitoring and load testing

<!-- END GENERATED: breadcrumb -->

# Monitoring and load testing

> [!NOTE]
> Source: the Grafana screenshots are from a course lecture recording (probably Projector, Highload Software Architecture); the thread-pool slide is from Mikhail Smarshchok, System Design for Interviews and Beyond.

## Resource monitoring

### Metrics

###### Load average

- `LA` is a measure of the amount of computational work that a computer system performs. The load average represents the average system load over a period of time
- System Load average is the average number of processes either in a `runnable` or `uninterruptible` sleep state
- Normal when it less than amount of CPU cores, e.g.
    - 8 core CPU, load average is 8 this is ok
    - 1 core CPU, load average is 8 this is bad

![2.png](../images/system.design.6/2.png)

###### RAM usage

- Running out of RAM indicates that the server is under severe load and application performance will almost certainly be noticeable to end users.
- Database uses RAM for load `indexes` and cache data

![3.png](../images/system.design.6/3.png)

###### SWAP usage

- Swap is a space on a disk that is used when the amount of physical RAM memory is full. When a Linux system runs out of RAM, inactive pages are moved from the RAM to the swap space.
- When available RAM is short or totally maxed out, Linux moves data from RAM to SWAP. 
- High SWAP usage means that you don’t have enough RAM
- Server might reboot if you will run out of SWAP

###### Disc usage

- Track current disk space used
- Monitor `Docker` images (prune unused images)
- Monitor logs if they are stored on the disk, because HDD is slower than this is the slower part of the system

![4.png](../images/system.design.6/4.png)

###### CPU usage

- `Idle` - idle task - when nothing to do
- `User` - running user space processes
- `System` - running the kernel
- `Iowait` - idle, while system making disk I/O request (_if this is high, it means that the disk is not enough, need to look at IO requests to HDD_)
- `Steal` - virtual CPU waits for a real CPU while the hypervisor is servicing another virtual processor
- `Softirq` - processor swtches context
- `Nice`  - users' priority processes that have been `niced`

![1.png](../images/system.design.6/1.png)

### Thread pool

![4.png](../images/system.design.7/4.png)

### Monitoring systems

- `Agents` - Software on every machine for collecting and reporting metrics and events
  - Telegraf
  - Zabbix
- `Storages` - Database with metrics and events
   - InfluxDB
   - ElasticSearch
   - Graphite
   - MySQL
   - Zabbix Server
   - Prometheus
- `Dashboards` - Visualization of metrics and events
   - Grafana
   - Kibana
   - Zabbix Frontend
   - Datadog

### Systems

- `TIG` - Telegraf, InfluxDB, Grafana
- `ELK` - ElasticSearch, Logstash, Kibana

---

## Stress testing

- `Stress testing` is a type of performance testing that verifies the stability and reliability of the system under extreme conditions. 
- The purpose of `stress testing` is to ensure that the system or application can handle the expected and unexpected load
- Stress testing can help to identify and fix performance issues, such as slow response times, high CPU or memory usage, database connectivity problems, or network latency.
- Can help find `bottlenecks` because the _system's speed depends on the slowest part of the system_
- `Tools`:
  - Apache JMeter
  - Siege
  - ab (Apache Benchmark)
  - Gatling
- `Approaches`:
  - **Load Testing** - Load testing is the most common approach to stress testing, which involves simulating the `expected user load` on a system or application and measuring its performance
  - **Performance Testing** - Performance testing is a stress testing approach that focuses on `measuring the response time of a system or application under different loads` and scenarios
  - **Spike Testing** - Spike testing is a stress testing approach that involves `simulating sudden spikes` in user activity or load on a system or application. Spike testing is used to evaluate the behavior of the system `under sudden and unexpected increases` in traffic, such as during a marketing campaign or product launch
  - **Endurance Testing** - Endurance testing is a stress testing approach that involves `measuring the performance` of a system or application `over an extended period of time`, usually several hours or days. Endurance testing is used to evaluate the system's ability to maintain its performance under a sustained load or stress
  - **Worsening Tests** - We create high load in part of production environment. Results affect real users. By observing the change in hardware metrics we can judge how these changes affect user metrics. So instead of spending weeks on improving something it’s easier to artificially slow down (worsen) that part and see if there is any impact

<!-- BEGIN GENERATED: nav -->

---

← [Reliability](reliability.md) · [Fundamentals](README.md) · [Locking](locking.md) →

<!-- END GENERATED: nav -->
