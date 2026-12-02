<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Fundamentals](README.md) › Numbers every programmer should know

<!-- END GENERATED: breadcrumb -->

# Numbers every programmer should know

> [!NOTE]
> Source: tables and conclusions from Alex Xu, System Design Interview - An Insider's Guide, Vol. 1, ch. 2 (values from Jeff Dean's "Numbers Everyone Should Know"); grid from Colin Scott, "Latency Numbers Every Programmer Should Know".

- [Latency Numbers Every Programmer Should Know](https://colin-scott.github.io/personal_website/research/interactive_latency.html)

- `ns` = nanosecond, `µs` = microsecond, `ms` = millisecond
    - `1 ns` = 10^-9 seconds
    - `1 µs`= 10^-6 seconds = 1,000 ns
    - `1 ms` = 10^-3 seconds = 1,000 µs = 1,000,000 ns

![numbers_1.png](../images/system.design.1/numbers_1.png)

![numbers_3.png](../images/system.design.1/numbers_3.png)

![numbers_2.png](../images/system.design.1/numbers_2.png)

- By analyzing the numbers we get the following conclusions:
    - Memory is fast but the disk is slow.
    - Avoid disk seeks if possible.
    - Simple compression algorithms are fast.
    - Compress data before sending it over the internet if possible.
    - Data centers are usually in different regions, and it takes time to send data between them.

<!-- BEGIN GENERATED: nav -->

---

← [Locking](locking.md) · [Fundamentals](README.md) · [Operational transformation](operational-transformation.md) →

<!-- END GENERATED: nav -->
