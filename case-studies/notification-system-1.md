<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Case studies](README.md) › Design a notification system #1

<!-- END GENERATED: breadcrumb -->

# Design a notification system #1

> [!NOTE]
> Source: Mikhail Smarshchok, System Design Interview (YouTube channel), notification service video (slides and figures).

## Requirements for a notification service

![notification_system_0001.png](../images/system.design.1/notification_system_0001.png)

## High-level architecture for a notification service

![notification_system_0002.png](../images/system.design.1/notification_system_0002.png)

## Frontend service for a notification service

![notification_system_0003.png](../images/system.design.1/notification_system_0003.png)

![notification_system_0004.png](../images/system.design.1/notification_system_0004.png)

## Metadata service for a notification service

- Responsible for storing metadata such as topics, subscriptions in the database.

![notification_system_0005.png](../images/system.design.1/notification_system_0005.png)

## Temporary storage for a notification service

- Temporary storage is used to store messages that are not yet delivered to subscribers.

![notification_system_0006.png](../images/system.design.1/notification_system_0006.png)

## Sender service for a notification service

![notification_system_0007.png](../images/system.design.1/notification_system_0007.png)

## Other discussion topics for a notification service

![notification_system_0008.png](../images/system.design.1/notification_system_0008.png)

<!-- BEGIN GENERATED: nav -->

---

← [Design a web crawler](web-crawler.md) · [Case studies](README.md) · [Design a notification system #2](notification-system-2.md) →

<!-- END GENERATED: nav -->
