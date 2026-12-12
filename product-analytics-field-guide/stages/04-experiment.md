---
number: 4
id: experiment
name: Experiment
question: Did it actually work?
icon: 🧪
explainers: size-the-test, dont-peek, why-ab-winners-shrink, bayes-rule
---

Randomised experiments are the most reliable evidence a product team has, but only when they are designed, checked and read with discipline. Most of the craft is in what happens around the t-test.

## Best practices

- Write the hypothesis, the primary metric, guardrails and the decision rule before launch.
- Size the test for the smallest effect worth shipping, and run full weekly cycles.
- Check trust first: sample ratio mismatch, A/A tests, exposure logging and dilution.
- Cut variance before adding traffic: CUPED or CUPAC, tight triggering, removing users the change can't affect.
- If you look early, use a sequential method built for it. Peeking with a fixed-horizon test inflates false wins.
- Expect winners to shrink after launch; keep holdouts to measure the real cumulative effect.

## Methods and tools

- Power analysis and MDE
- SRM and A/A checks
- CUPED / CUPAC
- Sequential testing (group sequential, always-valid)
- Guardrails with non-inferiority tests
- Holdouts
- Multiple-metric decision rules
