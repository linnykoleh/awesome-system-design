<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Patterns](README.md) › Microservices design patterns

<!-- END GENERATED: breadcrumb -->

# Microservices design patterns

> [!NOTE]
> Source: DesignGurus, Grokking Microservices Design Patterns (text and most figures); the Saga definition is quoted from Chris Richardson, microservices.io, "Pattern: Saga"; the Strangler Fig four-step figure is from Microsoft Azure Architecture Center, "Strangler Fig pattern"; the circuit breaker state diagram and the event-driven and saga infographics are from third-party authors (not identified).

## Strangler Fig Pattern

- It is an approach used in software development when transitioning from a monolithic architecture to a microservices architecture
- It refers to the gradual process of replacing parts of a legacy system with new applications and services.
- Here is how the strangler fig design pattern helps us replacing the legacy system:
  - `Incremental Replacement`: Instead of a big bang approach, replace the legacy system piece by piece. This reduces risks and allows for iterative feedback.
  - `Coexistence`: The new and old systems run side-by-side. As features are moved to the new system, traffic is rerouted accordingly, ensuring operations continue without disruption.
  - `Feedback Loops`: By gradually transitioning users, feedback can be obtained early and often. This ensures the new system meets user needs.
  - `Reduced Risk`: If a part of the new system has issues, it's easier to revert changes or fix them without affecting the entire system.
  - `Flexibility`: The pattern provides flexibility in adopting new technologies. As the industry evolves, the new system can evolve with it.
  - `End Goal`: Over time, the legacy system's functionality is entirely replaced by the new system. Once the old system has no more active users or features, it can be safely retired.

![3.png](../images/system.design.10/3.png)

- The implementation of the Strangler Pattern
  - `Identify Entry Points`: Choose parts of your legacy system you want to replace and build new services to replace old functionalities.
  - `Route Traffic`: Use a router/proxy to redirect traffic either to the old system or new service, based on what's been migrated.
  - `Incrementally Build & Replace`: Develop the new microservices and slowly replace old functionalities.
  - `Retire the Old`: Once all functionalities have been taken over by the new system, safely retire the old system.

![1.png](../images/system.design.10/1.png)

- The migration starts by identifying a piece of functionality that can be easily isolated and redirected from the legacy system to the new system. This piece of functionality is then rebuilt in the new system.
- Once it's fully tested and ready to go live, the Facade Interface starts redirecting requests for this functionality to the new system, while still sending the remaining requests to the legacy system. This gradual shift of responsibilities from the old system to the new one forms the crux of the Strangler Pattern.

![2.png](../images/system.design.10/2.png)

- **Proxy Layer**
  - `Feature flags`: Turning features on/off to test new functionalities.
  - `User segmentation`: Routing certain users to new services for A/B testing or phased rollouts.
  - `API versioning`: Directing requests based on version headers or paths.

## API Gateway Pattern

![4.png](../images/system.design.10/4.png)

- The API Gateway simplifies this by being the central point of communication. Services talk to the Gateway, and the Gateway talks to other services.
- It provides a consistent way to interact with all the services. The Gateway can translate calls and data formats, making life easier for the client.
- It can handle `authentication and authorization` centrally. Clients authenticate with the Gateway, and then the Gateway ensures that the clients are who they say they are.
- It can` distribute the incoming traffic` evenly across services, ensuring no single service is overwhelmed.
- It can `cache` responses from services, reducing the need for repeated calls and improving performance.
- It can `interact with legacy` services, providing a modern interface to them.
- The Gateway can `route requests` to the appropriate version of a service based on the client’s needs.
- The Gateway can `aggregate results` from multiple services and send a consolidated response back to the client.
- The Gateway can detect these failures and reroute requests or provide fallback responses to ensure the system remains robust.
- The Gateway can `transform incoming requests` into the format expected by each service.
- The Gateway can adapt responses to suit the needs of different clients.
- The Gateway can `collect logs` and monitoring data, providing a centralized point for observability.

### Key Differences between `API Gateway` and `Load Balancer`:

- **Focus**: Load balancers are focused on distributing traffic to prevent overloading servers and ensure high availability and redundancy. API Gateways are more about providing a central point for managing, securing, and routing API calls.
- **Functionality**: While both can route requests, the API Gateway offers more functionalities like API transformation, composition, and security.

### Load Balancer Before API Gateway

- **Most Common Setup**: The Load Balancer is placed in front of the API Gateway. This is the typical configuration in many architectures.
- **Functionality**: The Load Balancer distributes incoming traffic across multiple instances of the API Gateway, ensuring that no single gateway instance becomes a bottleneck.
- **Benefits**:
  - High Availability: This setup enhances the availability and reliability of the API Gateway.
  - Scalability: Facilitates horizontal scaling of API Gateway instances.
- **Example**: In a cloud-based microservices architecture, external traffic first hits the Load Balancer, which then routes requests to one of the several API Gateway instances. The chosen API Gateway instance then processes the request, communicates with the appropriate microservices, and returns the response.

### Load Balancer After API Gateway
 
- **Alternative Configuration**: In some cases, the API Gateway can be placed in front of the Load Balancer, especially when the Load Balancer is used to distribute traffic to various microservices or backend services.
- **Functionality**: The API Gateway first processes and routes the request to an internal Load Balancer, which then distributes the request to the appropriate service instances.
- **Use Case**: Useful when different services behind the API Gateway require their own load balancing logic.


## Backends For Frontends (BFF) Pattern

![5.png](../images/system.design.10/5.png)

- The Backends For Frontends pattern exists to create a user-centric, performance-optimized, and maintainable architecture in the microservices ecosystem. It’s all about giving each frontend exactly what it needs, while keeping things simple, fast, and tailored.
- When a single codebase serves multiple frontends, it becomes bloated and complex. It's harder to maintain, troubleshoot, and update. The more complex the system, the more time and resources it consumes, which could be used for other productive tasks.

![6.png](../images/system.design.10/6.png)

## Service Discovery Pattern

- The Service Discovery pattern addresses the above challenges by introducing a central registry and lookup mechanism
- Service Registry:
  - This registry is a database that maintains a list of services and their locations. 
  - When a service starts up, it registers itself with the Service Registry, providing its name and location. 
  - When a service needs to interact with another service, it queries the Service Registry to get the location of the required service.

![6.png](../images/system.design.10/9.png)

![10.png](../images/system.design.10/10.png)

## Circuit Breaker Pattern

- The Circuit Breaker Pattern solves problems  by failing fast and preventing repeated futile attempts once a service is known to be faulty. In practice, you wrap calls to an external service in a `Circuit Breaker component` that monitors the outcomes of those calls. Initially, the circuit breaker is in a `Closed state`, allowing calls to flow normally. It counts failures (such as exceptions or timeouts). When the number of failures reaches a certain threshold, the breaker "trips" to an `Open state`. In the `Open state`, calls are immediately rejected – for example, your code might instantly throw an exception or return a fallback value without even attempting the remote call. By doing this, the application avoids waiting on a likely unresponsive service,  thus preserving its own responsiveness and resources.
- Every call through the circuit breaker will perform a quick check of the state:
  - If `Closed`, just attempt the call and record the outcome.
  - If `Open`, skip the call and immediately return a failure (or use a fallback).
  - If `Half-Open`, allow the call (perhaps only a certain number of concurrent calls) and then adjust the state based on the result.
- the Circuit Breaker pattern introduces a slight overhead and some complexity in exchange for significant protection against cascading failures

![10.png](../images/system.design.10/12.png)

## Bulkhead pattern

- The essence of the Bulkhead pattern lies in isolation. Like the watertight compartments in a ship, the Bulkhead pattern partitions the components of a system into isolated units or 'bulkheads'. Each bulkhead is designed to operate independently of the others. So, if one bulkhead fails, the others can continue to function, thus preventing the failure from spreading across the system.
- Resource allocation is a critical aspect of the Bulkhead pattern because it prevents a failure in one bulkhead from consuming all the system's resources.
- For instance, if the user management service needs to interact with the inventory service, it could do so via a message queue or an API gateway. This way, if the inventory service fails, the failure doesn't directly impact the user management service.

## Retry Pattern

- By automatically retrying failed operations that are likely transient, the system can self-heal from brief interruptions and deliver a smoother experience to the user
- The core idea is simple: if an operation fails due to a temporary issue, wait a short period and try it again, on the assumption that the issue may have been resolved in the interim
- `Exponential backoff` - where each successive retry waits longer than the previous one
  - For instance, a backoff schedule might wait 1 second before the first retry, 2 seconds before the second, 4 seconds before the third, and so on.
  - Typically, implementations also `cap the maximum delay` to avoid waiting absurdly long (called capped exponential backoff).
- `Jitter` (Randomization) - introduce randomness into backoff timings so that retries are de-synchronized across clients.
- Idempotency & Side Effects - when integrating the Retry pattern, ensure that either the operation is safe to retry or the system has safeguards to prevent duplicate side effects.

## Sidecar Pattern

1. `Monitoring and Metrics Collection`:

- Gather metrics from each instance, but embedding monitoring code in each application would make things complex. 
- This is where a sidecar can come in handy. The sidecar can handle metrics collection, leaving your application code clean and focused on its core functionality.

2. `Logging`:

- Logging is another area where the Sidecar Pattern can be incredibly useful. 
- A sidecar can collect logs from the main application and forward them to a central logging system. 
- This approach abstracts away the complexity of logging, making your application easier to manage.

3. `Security and Authentication`:

- Here, a sidecar can play an essential role. Instead of embedding security and authentication logic into your main application, you can delegate it to a sidecar. 
- This simplifies your main application and makes security measures more consistent and easier to update.

4. `Networking Features`:

- A sidecar can handle service discovery, connection pooling, circuit-breaking, intelligent routing, and more. 
- This allows your application to focus on its business logic without worrying about networking intricacies.

## Saga Pattern

> - In the simplest terms, a saga is a sequence of local transactions. 
> - Each local transaction updates the database and publishes an event to trigger the next local transaction in the saga
> - If a local transaction fails because it violates a business rule, the saga executes a series of compensating transactions that undo the changes that were made by the preceding local transactions.
 
- It is designed to handle complex, distributed transactions by breaking them down into a series of local transactions, each with its own compensation transaction to undo the changes in case of failure
- There are two types of Saga Patterns: `Choreography` and `Orchestration`.
  - `choreography` could be a good option as it requires less coordination
  - as the transaction becomes more complex, `orchestration` can provide better visibility and control over the business transactio
- `The Saga Log `is a critical component that tracks the saga's progress. 
  - It records all the local transactions and compensating transactions that have been executed. 
  - This log serves as a memory of the saga, helping it resume from where it left off in case of a failure.

![13.png](../images/system.design.10/13.png)

## Event-Driven Pattern

![14.png](../images/system.design.10/14.png)

## CQRS Pattern

### Different Read and Write Database

![15.png](../images/system.design.10/15.png)

### Event Sourcing

![16.png](../images/system.design.10/16.png)

<!-- BEGIN GENERATED: nav -->

---

← [Managing Long Running Tasks](long-running-tasks.md) · [Patterns](README.md) · [Cloud design patterns](cloud-design-patterns.md) →

<!-- END GENERATED: nav -->
