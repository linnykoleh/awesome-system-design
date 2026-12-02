<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Fundamentals](README.md) › Bloom filter

<!-- END GENERATED: breadcrumb -->

# Bloom filter

> [!NOTE]
> Source: the definition is from Wikipedia, "Bloom filter" ([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)); the figure is from systemdesign.one (Neo Kim), Bloom filter article, Figure 6.

- `Bloom filter` is a space-efficient probabilistic data structure, that is used to test whether an element is a member
  of a set.
- `False positive` matches are possible
- `False negatives` are not – in other words, a query returns either **possibly in set** or **definitely not in set**
- Elements can be added to the set, but not removed (though this can be addressed with a "counting" filter);
- the more elements that are added to the set, the larger the probability of false positives.

![bloom_filter.png](../images/system.design.1/bloom_filter.png)

<!-- BEGIN GENERATED: nav -->

---

← [Queues and Kafka](queues-and-kafka.md) · [Fundamentals](README.md) · [Reliability](reliability.md) →

<!-- END GENERATED: nav -->
