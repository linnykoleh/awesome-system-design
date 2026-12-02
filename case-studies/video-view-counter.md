<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Case studies](README.md) › Design a system to count videos views

<!-- END GENERATED: breadcrumb -->

# Design a system to count videos views

> [!NOTE]
> Source: Mikhail Smarshchok, "System Design Interview - Step By Step Guide", System Design Interview YouTube channel (slides and notes); gossip-protocol slides: Mikhail Smarshchok, System Design for Interviews and Beyond (LeetCode course); gossip definition: Wikipedia, "Gossip protocol" ([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)).

## 1. Requirements clarifications for a system to count videos views

![sbs_1.png](../images/system.design.2/sbs_1.png)

## 2. Functional requirements API for a system to count videos views

![sbs_2.png](../images/system.design.2/sbs_2.png)

## 3. Non-functional requirements for a system to count videos views

- The most important requirements (should be focused first):
    - `scalability`
    - `performance`
    - `availability` or `consistency`
- Others (should be focused later):
    - `consistency`
    - `cost`

![sbs_3.png](../images/system.design.2/sbs_3.png)

## 4. High-level architecture diagram for a system to count videos views

![sbs_4.png](../images/system.design.2/sbs_4.png)

## 5. Define data model for a system to count videos views

- Clarify assumptions with interviewer what is better for the system
- Or combine both approaches

![sbs_5.png](../images/system.design.2/sbs_5.png)

## 6. Define databases for a system to count videos views

### SQL

- `Normalization` - minimise a data duplication across different tables

![sbs_6.png](../images/system.design.2/sbs_6.png)

![sbs_7.png](../images/system.design.2/sbs_7.png)

### NoSQL

- `Gossip protocol` is a process of computer peer-to-peer communication that is based on the way epidemics
  spread. It is a communication protocol in which nodes periodically `exchange state` information about themselves and
  about other nodes they know about. Each node in the cluster knows about every other node in the cluster.

![1.png](../images/system.design.8/1.png)

![2.png](../images/system.design.8/2.png)

![3.png](../images/system.design.8/3.png)

![4.png](../images/system.design.8/4.png)

![5.png](../images/system.design.8/5.png)

- `Quorum writes/reads` define a minimum number of nodes that must agree on the response
- NoSQL provides `availability` and `partition tolerance` (AP) guarantees, but no consistency guarantee

![sbs_8.png](../images/system.design.2/sbs_8.png)

### How to store data

![sbs_9.png](../images/system.design.2/sbs_9.png)

## 7. Processing service for a system to count videos views

![sbs_10.png](../images/system.design.2/sbs_10.png)

![sbs_11.png](../images/system.design.2/sbs_11.png)

![sbs_12.png](../images/system.design.2/sbs_12.png)

![sbs_13.png](../images/system.design.2/sbs_13.png)

## 8. Design diagram for data ingestion path for a system to count videos views

![sbs_14.png](../images/system.design.2/sbs_14.png)

![sbs_15.png](../images/system.design.2/sbs_15.png)

## 9. Design diagram for data retrieval path for a system to count videos views

![sbs_16.png](../images/system.design.2/sbs_16.png)

## 10. Details design diagram for a system to count videos views

![sbs_17.png](../images/system.design.2/sbs_17.png)

## 11. Technology stack for a system to count videos views

![sbs_18.png](../images/system.design.2/sbs_18.png)

## 12. Summary for a system to count videos views

![sbs_19.png](../images/system.design.2/sbs_19.png)

<!-- BEGIN GENERATED: nav -->

---

← [Top K Problem #2](top-k.md) · [Case studies](README.md) · [URL shortening system questions about system](url-shortener-questions.md) →

<!-- END GENERATED: nav -->
