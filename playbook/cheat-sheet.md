<!-- origin: own -->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Interview playbook](README.md) › System Design Cheat Sheet

<!-- END GENERATED: breadcrumb -->

# System Design Cheat Sheet

## Architecture, Tradeoffs, Scalability

### Opening / Clarification

- “Before we go ahead, I have a few clarifying questions I’d like to ask.”
- “Does that sound OK?”
- “I’m going to take a few seconds to think about that, if that’s OK with you.”
- “I want to first clarify the functional and non-functional requirements.”
- “From a user experience perspective…”
- “I will come back to it after satisfying all functional requirements.”

### High-Level Design

- “High-level design is in place, now let’s go deeper.”
- “The simplest solution would be…”
- “The most practical approach is…”
- “I would initially optimize for simplicity.”
- “At this scale I would avoid premature optimization.”
- “We can evolve this architecture once bottlenecks appear.”
- “It’s overkill here.”
- “I was intentionally vague about it.”

### Scalability / Distributed Systems

- “This design scales horizontally.”
- “To reduce coupling…”
- “For fault tolerance…”
- “To avoid a single point of failure…”
- “The bottleneck usually appears when…”
- “At high load…”
- “The main concern here becomes coordination in distributed systems.”
- “Partitioning strategy is one of the most important long-term architectural decisions.”
- “Perfectly even traffic distribution rarely exists in real systems.”
- “This becomes expensive under heavy concurrency.”

### Databases

- “The most expensive part is the database, this is a bottleneck.”
- “For SQL database we could use normalization to keep other data in another table.”
- “For NoSQL database we could use denormalization to keep all data in one table.”
- “Replication improves reads, but not write scalability.”
- “Caching improves latency but introduces cache invalidation complexity.”
- “Strong consistency means every read returns the latest write.”
- “This design prioritizes availability over strict consistency.”
- “This introduces eventual consistency, so idempotency becomes important.”

### Tradeoffs

- “The main trade-off is…”
- “This is a tradeoff between operational complexity and scalability.”
- “This approach improves scalability because…”
- “I’m choosing eventual consistency here.”
- “The tradeoff is that the like count can be stale for a few seconds, but we get significantly cheaper reads and survive replica failures.”
- “For likes, that’s acceptable. For payments, it wouldn’t be.”
- “Maybe this is a problem, maybe not, we need to discuss it with the product manager.”

## Senior-Level Phrases, Experience, Confidence

### Senior-Level Architecture Phrases

- “We need to fix the root problem.”
- “The core problem is…”
- “The key point is…”
- “The important part here is…”
- “This solution sucks at this problem for two concrete reasons.”
- “The biggest operational challenge here is…”
- “The main complexity comes from distributed coordination.”
- “This is where eventual consistency starts to matter.”
- “This architecture optimizes for read-heavy workloads.”
- “This architecture optimizes for write throughput.”
- “This is a classic latency vs consistency tradeoff.”
- “We should also consider GDPR and data retention policies, but I’ll keep them out of scope for now and focus on scalability.”

### Performance / Optimization

- “We could utilize a space-efficient probabilistic data structure like a bloom filter.”
- “Caching reduces latency significantly.”
- “The hot partition problem becomes visible when…”
- “This endpoint is likely to become CPU-bound.”
- “This component is network-bound rather than compute-bound.”
- “The write path is usually more expensive than the read path.”
- “This optimization only makes sense at scale.”
- “I would avoid introducing operational complexity too early.”

### Production Experience

- “In production we solved this by…”
- “One issue we faced was…”
- “What worked well for us…”
- “We observed that…”
- “In distributed systems this often leads to…”
- “One common production issue is retry storms.”
- “We had to introduce backpressure because…”
- “We solved this using asynchronous processing.”
- “Idempotency became critical once retries were introduced.”
- “One thing we learned in production is that metrics and observability are essential.”

## Confidence / Communication

- “Let me structure my thoughts first.”
- “I’ll start simple and evolve the design gradually.”
- “I’ll first design for correctness, then optimize for scale.”
- “I’ll make a few assumptions to move faster.”
- “I’ll explicitly call out tradeoffs as we go.”
- “I’ll prioritize reliability and operational simplicity first.”
- “The simplest working solution is usually the best starting point.”
- “I’d like to discuss alternative approaches as well.”
- “This depends heavily on product requirements and traffic patterns.”

### Emergency Fallback Phrases

- “I would validate this assumption with real production metrics.”
- “At this point I would benchmark both approaches.”
- “Without concrete traffic numbers, I’d avoid over-engineering.”
- “This depends on read/write ratio.”
- “The final decision depends on consistency requirements.”
- “This is a business tradeoff as much as a technical one.”
- “I would revisit this decision once the system reaches scale.”

<!-- BEGIN GENERATED: nav -->

---

← [Common tradeoffs](tradeoffs.md) · [Interview playbook](README.md) · [Common Bottlenecks](bottlenecks.md) →

<!-- END GENERATED: nav -->
