---
title: Evaluating Enterprise Analytics Agents: An End-to-End, Trace-Backed Methodology
source: arXiv (Kolli et al.)
url: https://arxiv.org/abs/2609.09182
stage: ai
type: paper
level: deep
added: 2026-12
date: 2026 · Preprint
pick: 9
question: Can an AI analyst give the right answer for the wrong reason?
focus: Read sections 5 and 6.5. This is a small, controlled case study of two configurations. A different query path can be valid, so the figure measures instability and cannot be read as an error rate.
exercise: Ask the same revenue question three times. Compare source tables, grain, time window, deductions and stated causes. Flag unsupported differences even if the totals match.
---

In an internal marketplace study, one agent configuration changed its table set or interpretation across repeated runs on 41 of 50 questions. The authors show how to inspect the steps behind the answer.
