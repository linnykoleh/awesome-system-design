<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Patterns](README.md) › High-load architecture

<!-- END GENERATED: breadcrumb -->

# High-load architecture

> [!NOTE]
> Source: the 'System Design Blueprint' infographic is by Love Sharma (Dev Genius, 2023); the architecture overview diagram is from donnemartin/system-design-primer (see the caption under it); the SPOF, bottleneck and microservices definitions follow Wikipedia ([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)); the event-driven patterns probably follow Martin Fowler's 'What do you mean by Event-Driven?'; the high-load principles probably follow the Projector Highload Software Architecture course; the pattern one-liners and the N-tier, CQRS and MapReduce diagrams are third-party (origin not identified).

## System Design Blueprint: The Ultimate Guide

![sys_design_blue_print.png](../images/system.design.1/sys_design_blue_print_1.png)

![sys_design_blue_print_2.png](../images/system.design.1/sys_design_blue_print_2.png)

## High Load Applications Architecture

### Problems

- `Single point of failure` - `SPOF` is a part of a system that, if it fails, will stop the entire system from working. SPOFs are undesirable in any system with a goal of high availability or reliability.
- `Bottlenecks` - Bottleneck occurs when the capacity of an application or a computer system is severely limited by a single component. It has lowest throughput of all parts of the transaction path. **System works as fast as the slowest part of the system**.

### Main principles

- Reliability
- Scalability
- Efficiency
- Performance

### Simplicity is a key

- It is better to have a bunch of simple components in the system.
- Simple things are easier to understand, analyze, improve, replace.
- Look at `SOLID`. `S` there stands exactly for that - `Single Responsibility Principle`. Each component in the system should serve one and only one goal.

### Proper approach for building High Load Applications

- Always keep in mind what is your main goal
- Start with `simplest` solution (**Simple is not weak**)
- Continuously look for `bottlenecks` and `SPOFs` - improve first and avoid second
- Split complex things into `simple` ones

### Architecture Patterns

![common.png](../images/common.png)

<sub>Source: system design overview diagram from [The System Design Primer](https://github.com/donnemartin/system-design-primer) by Donne Martin, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).</sub>

#### Load Balancer

- This pattern is used to distribute incoming traffic evenly across multiple servers to prevent overload and improve the system's overall performance. Load balancing patterns can be applied at different levels, including network, transport, application, and database.

#### N Tier

- This pattern involves dividing an application into separate tiers, each responsible for a different aspect of the application, making it easier to scale and manage

![n-tier.webp](../images/system.design.6/n-tier.webp)

#### Event Notification

- Is a pattern in which a system sends an event in order to notify other systems of a change.
- A defining feature of this architecture is that the system doesn't expect a response from the event at all.
- There should be a separation between the logic that sends the event and any logic that get triggered by it.
- This pattern is handy because it makes a lower level of coupling simple.

![event-notification.png](../images/system.design.6/event-notification.png)

#### Event-carried State Transfer

- The event-carried state transfer pattern is very similar to the event notification pattern.
- It often shows up when you're looking for less communication between systems.
- This is achieved by duplicating data across multiple systems
- Write operations are done on the `master`, and then the `replica` can be accessed by other systems.

![5.png](../images/system.design.6/5.png)

#### Event Sourcing

- This pattern is less commonly used but the main idea of event sourcing all changes to a systems state is recorded as an event.
- You should be able to recreate the current state by replaying all previous events.
- This is a fundamentally different way of looking at a system because the event store is the source of truth, not the database.
- A commonly used example for describing this pattern is a version control system like git where each commit is an event.
- Built for `audit` and `replay` purposes. Finance systems use this pattern a lot.

#### CQRS

- `Command Query Responsibility Segregation` Pattern: This pattern separates read and write operations, allowing for the scaling and optimization of each independently.

![6.png](../images/system.design.6/6.png)

#### Map-Reduce

- This pattern is commonly used in big data processing and involves splitting large data sets into smaller chunks, processing them independently, and then combining the results.

![7.png](../images/system.design.6/7.png)

#### Microservices

- It is a variant of the service-oriented architecture (`SOA`) architectural style that structures an application as a collection of loosely coupled services.
- In a microservices architecture, services are fine-grained and the protocols are lightweight.

<!-- BEGIN GENERATED: nav -->

---

[Patterns](README.md) · [Real-time Updates](real-time-updates.md) →

<!-- END GENERATED: nav -->
