---
title: Diagnosing Sample Ratio Mismatch in A/B Testing
source: Microsoft ExP
url: https://www.microsoft.com/en-us/research/articles/diagnosing-sample-ratio-mismatch-in-a-b-testing/
stage: experiment
type: engineering
level: start
added: 2026-12
date: 2020
pick: 6
question: Why did a bot filter remove the most engaged users?
focus: Start with the carousel, then read the taxonomy of sample ratio mismatch. Randomisation can work perfectly and a later filter can still remove users unevenly.
exercise: Compare actual allocation with the plan before and after each exclusion. If the treatment can affect the behaviour a filter uses, compare removal rates and audit the excluded group.
---

An MSN carousel appeared to reduce engagement. It had actually made some people active enough to trigger a bot filter, and restoring them to the analysis reversed the result.
