<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Fundamentals](README.md) › Operational transformation

<!-- END GENERATED: breadcrumb -->

# Operational transformation

> [!NOTE]
> Source: the figure is from Wikipedia, "Operational transformation" (see the caption under it).

- Links:
  - https://medium.com/coinmonks/operational-transformations-as-an-algorithm-for-automatic-conflict-resolution-3bf8920ea447
  - https://en.wikipedia.org/wiki/Operational_transformation
  - https://en.wikipedia.org/wiki/Conflict-free_replicated_data_type

![22.png](../images/system.design.8/22.png)

<sub>Source: [Basicot.png](https://commons.wikimedia.org/wiki/File:Basicot.png) (basic idea behind OT) by Nusnus, Wikimedia Commons, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).</sub>

- `Operational Transformation` (OT) is an algorithm that allows multiple users to edit the same document simultaneously without conflicts. Simply put, it ensures that all changes to the document are applied in the correct order, even if they arrive with a delay or in a different sequence.
- How it works:
  1. Each user makes changes. For example, two users are editing a text document:
    - User A inserts the letter "X" at position 2.
    - User B deletes a letter at position 5. 
  2. The system sends the changes to the server
     - A’s operation looks like "insert 'X' at position 2".
     - B’s operation looks like "delete character at position 5".
  3. The server transforms the changes if they conflict
     - If the changes don’t interfere with each other, the server simply applies them.
     - If they affect the same positions (e.g., A inserted a letter before B deleted a character), the server adjusts them so that all clients see a consistent version.
  4. Clients receive updates and apply them
     - Thanks to OT, all users see the same final text, regardless of the order in which their changes arrived.
- The core principle of OT:
  - If two users work independently, their changes can be reordered so that the final result is as if they had been applied sequentially, without losing any data.

<!-- BEGIN GENERATED: nav -->

---

← [Numbers every programmer should know](latency-numbers.md) · [Fundamentals](README.md) · [REST API example](rest-api.md) →

<!-- END GENERATED: nav -->
