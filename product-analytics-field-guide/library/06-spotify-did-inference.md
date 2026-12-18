---
title: How to Accurately Test Significance with Difference in Difference Models
source: Spotify
url: https://engineering.atspotify.com/2023/9/how-to-accurately-test-significance-with-difference-in-difference-models
stage: causal
type: engineering
level: deep
added: 2026-12
date: 2023
question: Can a longer time series make you too confident?
focus: Read the null simulation and method comparison. Results depend on the number of independent units and feasible assignments. A better uncertainty estimate cannot repair a poor comparison group.
exercise: Re-run a market launch analysis on pre-launch periods with sham dates. Check how often the method signals an effect and whether any proposed reshuffling respects how markets were actually chosen.
---

Spotify simulates a world with no treatment effect and still finds false wins when adjacent days move together. It compares averaging, clustering and permutation tests for difference-in-differences analyses.
