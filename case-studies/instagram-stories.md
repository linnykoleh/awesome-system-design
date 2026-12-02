<!-- origin: own -->
<!-- BEGIN GENERATED: breadcrumb -->

[Home](../README.MD) › [Case studies](README.md) › Instagram stories system

<!-- END GENERATED: breadcrumb -->

# Instagram stories system

## Functional Requirements:

- Users can upload images, videos as "stories"
- Stories are visible to followers for 24 hours.
- Users can view stories in chronological or other priority orders

## Non-functional Requirements:

- Low latency for uploading and viewing stories.
- Highly available and reliable system.
- Scalable to handle millions of concurrent users.
- Data privacy and access control (e.g., only followers can view stories).

## High-level Architecture:

![24.png](../images/system.design.7/24.png)

1. User goes to `Write API` and find the best location for uploading story, `Write API` fire event for transcoding and saves location to DB
2. `Transcoding farm` is doing transcoding in different dimensions
3. Save transcoded results to `Object Storage` and save metadata to `DB`
4. Fire event for scheduled story expiration
5. `Transcoding farm` notifies Stories Service that story is ready for other users
6. `Stories Service` updates `Stories Cache` for every user
7. After 24H `workers` receive event for story expiration and then remove files in `Object store` and clear `DB`
8. User read stories from `Stories Cache`

<!-- BEGIN GENERATED: nav -->

---

← [Design Instagram #2](instagram-2.md) · [Case studies](README.md) · [Designing Google Docs](google-docs.md) →

<!-- END GENERATED: nav -->
