<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Fundamentals](README.md) › Reliability

<!-- END GENERATED: breadcrumb -->

# Reliability

> [!NOTE]
> Source: slides from Mikhail Smarshchok, System Design for Interviews and Beyond (autoscaling, data center/AZ/region); the cascading-failures frame is from Gaurav Sen's YouTube video "How to avoid cascading failures in a distributed system"; one availability-zone diagram is from the Microsoft Azure documentation, the other is probably from TechTarget.

## Autoscaling

- Scaling policies (metric-based, schedule-based, predictive)

![autoscaling.png](../images/system.design.3/autoscaling.png)

---

## How to avoid cascading failures in a distributed system

![cascading_failures_in_distributed_system.png](../images/system.design.3/cascading_failures_in_distributed_system.png)

- `Caching` - key value store
- `Gradual deploy`

---

## Region vs Availability Zone

- `Region` is a geographical area. Each region consists of availability zones. Each region is completely independent.
    - Example: us, uk, eu
- `Availability zone` is one or more data centers in region:
    - Example: 3 data centers in one availability zone or 2 data centers in another availability zone

![region_availability_zone_1.png](../images/system.design.4/region_availability_zone_1.png)

![region_availability_zone_2.png](../images/system.design.4/region_availability_zone_2.png)

![22.png](../images/system.design.6/22.png)

![23.png](../images/system.design.6/23.png)

<!-- BEGIN GENERATED: nav -->

---

← [Bloom filter](bloom-filter.md) · [Fundamentals](README.md) · [Monitoring and load testing](monitoring-and-load-testing.md) →

<!-- END GENERATED: nav -->
