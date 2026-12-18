---
title: Introducing Impressions at Netflix (Part 1)
source: Netflix
url: https://netflixtechblog.com/introducing-impressions-at-netflix-e2b67c88c9fb
stage: instrument
type: engineering
level: practitioner
added: 2026-12
date: 2025
question: What can you learn from a title nobody clicked?
focus: Focus on filtering and enrichment, then the column checks. A valid movie ID still leaves a weak record if the page and row that gave it prominence are missing.
exercise: For one unclicked listing, reconstruct its page, row, rank and earlier appearances. Keep listings with no recorded exposure out of the “shown and skipped” group.
---

Netflix preserves which titles appeared, where they appeared and which profile saw them. That history helps distinguish a title someone passed over from one they never encountered.
