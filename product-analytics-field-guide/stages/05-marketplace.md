---
number: 5
id: marketplace
name: Marketplaces & networks
question: When does a simple A/B test lie?
icon: 🕸️
explainers: 
---

In a marketplace, treated and control users share the same supply. Helping one group can quietly hurt the other, and a user-split test then overstates the effect. Two-sided products need designs that respect the shared pool.

## Best practices

- Ask first: do treatment and control compete for the same inventory, sellers, drivers or attention? If yes, expect bias.
- Randomise at the level where the interference stops: region, time window (switchback) or graph cluster.
- In switchbacks, analyse at the unit you randomised and use cluster-robust errors.
- Measure both sides of the market and the match between them, not only the side you treated.
- Run a split-level comparison (user-level vs cluster-level) now and then to see how big the bias really is.

## Methods and tools

- Switchback (time-split) tests
- Region / market split
- Cluster and ego-cluster randomisation
- Two-sided randomisation
- Interference bias checks
