---
title: Users and identity stitching
source: Snowplow
url: https://docs.snowplow.io/docs/modeling-your-data/modeling-your-data-with-dbt/package-features/identity-stitching/
stage: instrument
type: guide
level: practitioner
added: 2026-12
date: Updated 2026
question: Whose cart is it on a shared phone?
focus: Find the multiple-user-ID example. This is a specific mapping policy. Which events belong together depends on what the product knows at the time of each action.
exercise: On a test device, browse anonymously, sign in as A, log out and buy as B. Check whether either account inherits the other’s history when you rebuild the table.
---

Snowplow shows how its standard identity map assigns a browser identifier to the latest signed-in user. On a shared device that choice can change who gets credit for earlier activity.
