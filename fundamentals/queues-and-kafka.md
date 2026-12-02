<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Fundamentals](README.md) › Queues and Kafka

<!-- END GENERATED: breadcrumb -->

# Queues and Kafka

> [!NOTE]
> Source: Mikhail Smarshchok, System Design for Interviews and Beyond (log, index, push/pull, sharding and delivery-guarantee slides); Hello Interview, Kafka deep dive (Kafka diagrams and terminology); the Apache Kafka documentation, Introduction (one sentence); Neha Narkhede, Gwen Shapira, Todd Palino, Kafka: The Definitive Guide, ch. 4 (consumer-group example text and Figures 4-1 to 4-5).

## Queue

### Log file

![5.png](../images/system.design.7/5.png)

![6.png](../images/system.design.7/6.png)

![7.png](../images/system.design.7/7.png)

### Index for log files

![8.png](../images/system.design.7/8.png)

![14.png](../images/system.design.7/14.png)

### Time series data

![9.png](../images/system.design.7/9.png)

### Push vs pull

![25.png](../images/system.design.7/25.png)

![11.png](../images/system.design.8/11.png)

### Sharding

![12.png](../images/system.design.8/12.png)

### Message delivery guarantees

- At-most-once guarantee
- At-least-once guarantee
- Exactly-once guarantee

![message-delivery-guarantees.png](../images/system.design.3/message-delivery-guarantees.png)

![At-most-once-guarantee.png](../images/system.design.3/At-most-once-guarantee.png)

![At-least-once guarantee.png](../images/system.design.3/At-least-once-guarantee.png)

![Exactly-once guarantee.png](../images/system.design.3/Exactly-once-guarantee.png)

### Kafka

- https://www.hellointerview.com/learn/system-design/deep-dives/kafka

![18.png](../images/system.design.8/18.png)

![19.png](../images/system.design.8/19.png)

#### Terminology

- `Brokers` - a Kafka cluster is made up of multiple `brokers`. These are just individual servers (they can be physical or virtual). Each broker is responsible for storing data and serving clients. The more brokers you have, the more data you can store and the more clients you can serve.
- `Partitions` - each broker has a number of `partitions`. Each partition is an ordered, immutable sequence of messages that is continually appended to - think of like a log file. `Partitions` are the way Kafka scales as they allow for messages to be consumed in parallel.
- `Topic` is just a logical grouping of partitions. `Topics` are the way you publish and subscribe to data in Kafka. When you publish a message, you publish it to a topic, and when you consume a message, you consume it from a topic. Topics are always multi-producer; that is, a topic can have zero, one, or many producers that write data to it.
- `Producers` are the ones who write data to topics
- `Consumers` are the ones who read data from topics.
- You can use Kafka as either a `message queue` or a `stream`. Frankly, the distinction here is minor. The only meaningful difference is with how consumers interact with the data. In a `message queue`, consumers read messages from the queue and then acknowledge that they have processed the message. In a `stream`, consumers read messages from the stream and then process them, but they don't acknowledge that they have processed the message. This allows for more complex processing of the data.
- `Single broker` can store around `1TB` of data and handle around `10,000` messages per second
- `Message` consists of one required field, the `value`, and three _optional_ fields: 
  - `Partition key` is used to determine which partition the message is sent to
  - `Timestamp` is used to order messages within a partition. 
  - `Headers`, like HTTP headers, are key - value pairs that can be used to store metadata about the message.
- The biggest impact you can have to `performance` comes back to your choice of `partition key`. The goal is to maximize parallelism by ensuring that messages are **evenly** distributed across partitions

#### Example how consumers consume messages from topic

1. Let’s take topic T1 with four partitions. Now suppose we created a new consumer, C1, which is the only consumer in group G1, and use it to subscribe to topic T1. Consumer C1 will get all messages from all four t1 partitions. 

![23.png](../images/system.design.10/23.png)

2. If we add another consumer, C2, to group G1, each consumer will only get messages from two partitions. Perhaps messages from partition 0 and 2 go to C1 and messages from partitions 1 and 3 go to consumer C2

![24.png](../images/system.design.10/24.png)

3. If G1 has four consumers, then each will read messages from a single partition.

![25.png](../images/system.design.10/25.png)

4. If we add more consumers to a single group with a single topic than we have partitions, some of the consumers will be idle and get no messages at all

![26.png](../images/system.design.10/26.png)

5. If we add a new consumer group G2 with a single consumer, this consumer will get all the messages in topic T1 independent of what G1 is doing. G2 can have more than a single consumer, in which case they will each get a subset of partitions, just like we showed for G1, but G2 as a whole will still get all the messages regardless of other consumer groups.

![27.png](../images/system.design.10/27.png)

<!-- BEGIN GENERATED: nav -->

---

← [Caching](caching.md) · [Fundamentals](README.md) · [Bloom filter](bloom-filter.md) →

<!-- END GENERATED: nav -->
