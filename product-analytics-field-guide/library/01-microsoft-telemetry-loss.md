---
title: Trustworthy Experimentation Under Telemetry Loss
source: Microsoft Research
url: https://arxiv.org/pdf/1903.12470
stage: instrument
type: paper
level: deep
added: 2026-12
date: 2018 · CIKM
pick: 2
question: How did a bug make Skype ratings look 8% better?
focus: The opening example takes one page. Section 2.3 adds a OneNote test in which the full population looked balanced while first-time users did not. Section 4 explains how to estimate loss.
exercise: Start with a separate record of eligible survey sessions. Compare submission and receipt rates by variant, device and failure state, including sessions with no recorded response.
---

A new survey appeared to improve Skype ratings by 8% because some treatment clients failed to send poor ratings. After the fix, the repeat test found no statistically significant difference.
