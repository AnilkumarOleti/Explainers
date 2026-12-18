---
title: How do we preserve the integrity of business metrics while safeguarding our users privacy choice?
source: Mozilla
url: https://blog.mozilla.org/data/2024/12/06/how-do-we-preserve-the-integrity-of-business-metrics-while-safeguarding-our-users-privacy-choice/
stage: instrument
type: engineering
level: practitioner
added: 2026-12
date: 2024
question: Why did last quarter’s installs change?
focus: Follow the five-install example. Mozilla reviews the new aggregate for identifying dimensions and preserves an unknown category for the part that cannot be assigned.
exercise: Ask which totals can still be reproduced after deletion. Reconcile a historical breakdown to its published total and identify any portion that has to remain unallocated.
---

After users request deletion, a fresh calculation can yield fewer installs. Mozilla’s example keeps the historical aggregate stable while leaving some installs unattributed when adding a new channel breakdown.
