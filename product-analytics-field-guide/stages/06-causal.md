---
number: 6
id: causal
name: Causal beyond A/B
question: What if we can't randomise?
icon: 🔍
explainers: causal-inference, ghost-line
---

Pricing changes, launches to everyone, policy shifts and marketing all happen without a control group. Quasi-experimental methods rebuild a believable counterfactual; ML-based methods find who benefits most.

## Best practices

- Name the counterfactual out loud: what would have happened without the change, and what stands in for it?
- Prefer designs with a clean comparison group: difference-in-differences, synthetic control, regression discontinuity.
- State the assumption each method needs (parallel trends, no hidden confounders) and test it where you can.
- Use heterogeneous-effect and uplift models to target treatments, but validate them on randomised data.
- For long-term outcomes, use surrogate indices built and checked on past experiments.

## Methods and tools

- Difference-in-differences
- Synthetic control
- Propensity scores and IPTW
- Instrumental variables
- Uplift / CATE models
- Surrogate index for long-term effects
