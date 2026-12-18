---
title: Inside OpenAI’s in-house data agent
source: OpenAI
url: https://openai.com/index/inside-our-in-house-data-agent/
stage: ai
type: engineering
level: practitioner
added: 2026-12
date: 2026
question: How do you test two different SQL queries that might both be right?
focus: Jump to the evaluation section after reviewing the context layers. One matching result can hide a semantic error if the current data never exercises the distinction.
exercise: Test a net sales question on a small fixture containing cancellations, partial refunds and duplicate item rows. Include an example where two plausible definitions yield different answers.
---

OpenAI describes curating reference questions and hand-written SQL, running the agent’s query and comparing the results. The grader considers both query logic and returned data so equivalent SQL can pass.
