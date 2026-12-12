# 🧭 The Product Analytics Field Guide

**Read it here: https://anilkumaroleti.github.io/Explainers/product-analytics-field-guide/**

A one-place guide to product analytics, end to end: nine stages from a raw event to a decision, the best practices at each stage, and 48 hand-picked reads from teams that do product analytics well. On the page you can tick the practices your team already follows to see where to start, and filter the library by stage, level and type.

## The stages

1. 📡 **Instrument**: Can we trust what we collect? (5 reads, [stage file](stages/01-instrument.md))
2. 🎯 **Define**: What does success mean? (7 reads, [stage file](stages/02-define.md))
3. 🩺 **Monitor & diagnose**: What changed, and why? (2 reads, [stage file](stages/03-monitor.md))
4. 🧪 **Experiment**: Did it actually work? (13 reads, [stage file](stages/04-experiment.md))
5. 🕸️ **Marketplaces & networks**: When does a simple A/B test lie? (5 reads, [stage file](stages/05-marketplace.md))
6. 🔍 **Causal beyond A/B**: What if we can't randomise? (4 reads, [stage file](stages/06-causal.md))
7. 🧭 **Decide & share**: How does evidence become a decision? (3 reads, [stage file](stages/07-decide.md))
8. 🏗️ **Scale the practice**: How do the best teams organise? (4 reads, [stage file](stages/08-scale.md))
9. 🤖 **AI-era analytics**: What changes when AI writes the SQL? (5 reads, [stage file](stages/09-ai.md))

## The library

### 📡 Instrument

| Read | Source | Level | Why read it |
|---|---|---|---|
| [Data Quality Score: the next chapter of data quality at Airbnb](https://medium.com/airbnb-engineering/data-quality-score-the-next-chapter-of-data-quality-at-airbnb-851dccda19c3) | Airbnb | Practitioner | From enforcement to incentives: a score on every data asset that tells producers what to fix and consumers what to trust. |
| [Data Quality at Airbnb, Part 2: A New Gold Standard](https://medium.com/airbnb-engineering/data-quality-at-airbnb-870d03080469) | Airbnb | Practitioner | How Airbnb certified its most important tables (Midas) and made certified data visible everywhere people work. |
| [Plan your taxonomy (data planning playbook)](https://amplitude.com/docs/data/data-planning-playbook) | Amplitude Docs | Practitioner | A step-by-step method: business objectives, then key metrics, then events and properties, with naming and deprecation rules. |
| [Best practices for creating or evolving your analytics tracking](https://amplitude.com/blog/analytics-tracking-practices) | Amplitude | Start here | Start from goals, keep environments separate, enforce the plan and give it an owner. The basics most teams skip. |
| [Product analytics event instrumentation best practices](https://launchdarkly.com/docs/guides/metrics/pa-event-instrumentation) | LaunchDarkly | Start here | Short and practical: events should answer questions, and the taxonomy belongs in a shared, version-controlled document. |

### 🎯 Define

| Read | Source | Level | Why read it |
|---|---|---|---|
| [GMV retention: the marketplace metric most ignore](https://a16z.com/gmv-retention-the-marketplace-metric-most-ignore/) | a16z | Practitioner | Why cohort GMV retention separates a 'layer cake' marketplace from a leaky bucket, with a template and benchmarks. |
| [The marketplace glossary](https://a16z.com/the-marketplace-glossary/) | a16z | Start here | Plain definitions of liquidity, network effects and search friction, the shared vocabulary for a C2C analytics team. |
| [13 metrics for marketplace companies](https://a16z.com/13-metrics-for-marketplace-companies/) | a16z | Start here | The standard checklist for two-sided businesses: GMV vs revenue, take rate, match rate, market depth, cohorts. |
| [How Airbnb achieved metric consistency at scale (Minerva, part 1)](https://medium.com/airbnb-engineering/how-airbnb-achieved-metric-consistency-at-scale-f23cc53dea70) | Airbnb | Practitioner | Why Airbnb built one metrics platform so every dashboard and experiment computes the same number the same way. |
| [The North Star Playbook](https://amplitude.com/books/north-star/about-north-star-framework) | Amplitude | Start here | The original guide to choosing one metric of customer value and the input metrics teams can move day to day. |
| [North Star framework vs KPI tree](https://mixpanel.com/blog/north-star-framework-vs-kpi-tree/) | Mixpanel | Practitioner | A useful split between algebraic metric trees (exact maths) and hypothesis trees (bets you test), and when to use each. |
| [A Dirty Dozen: twelve common metric interpretation pitfalls](https://www.microsoft.com/en-us/research/uploads/prod/2020/08/2017-08-KDDMetricInterpretationPitfalls.pdf) | Microsoft | Practitioner | Twelve ways a correct metric still misleads, plus a taxonomy of metric types (data quality, goal, guardrail, local). |

### 🩺 Monitor & diagnose

| Read | Source | Level | Why read it |
|---|---|---|---|
| [Analyzing anomalies with ThirdEye](https://engineering.linkedin.com/blog/2020/analyzing-anomalies-with-thirdeye) | LinkedIn | Practitioner | What happens after the alert: dimension drill-downs, related metrics and events to find why a number moved. |
| [Introducing ThirdEye: LinkedIn's business-wide monitoring platform](https://engineering.linkedin.com/blog/2019/01/introducing-thirdeye--linkedins-business-wide-monitoring-platfor) | LinkedIn | Practitioner | Anomaly detection and root-cause analysis treated as one loop, across every business metric. |

### 🧪 Experiment

| Read | Source | Level | Why read it |
|---|---|---|---|
| [Designing experimentation guardrails](https://medium.com/airbnb-engineering/designing-experimentation-guardrails-ed6a976ec669) | Airbnb | Practitioner | Three guardrails (impact, power, stat-sig negative) that stop one team's win from becoming another team's loss. |
| [Improving experimental power through CUPAC](https://careersatdoordash.com/blog/improving-experimental-power-through-control-using-predictions-as-covariate-cupac/) | DoorDash | Deep dive | CUPED with an ML prediction as the covariate. DoorDash cut switchback test length by more than a quarter. |
| [Sharpening the blur: removing dilution to maximize experiment power](https://careersatdoordash.com/?p=12409) | DoorDash | Practitioner | The free win most teams miss: assign and log only users the change can affect. Dilution can double test length. |
| [Reducing experiment duration with predicted control variates](https://www.etsy.com/codeascraft/reducing-experiment-duration-with-predicted-control-variates) | Etsy | Deep dive | A marketplace's path from CUPED to CUPAC, with the pipeline and the measured variance reductions. |
| [Trustworthy Online Controlled Experiments (book site)](https://experimentguide.com/) | Kohavi, Tang & Xu | Start here | The reference book on A/B testing, by leaders from Microsoft, Google and LinkedIn. Chapter 1 is free on the site. |
| [Patterns of trustworthy experimentation: post-experiment stage](https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-post-experiment-stage/) | Microsoft ExP | Practitioner | The checks to run before believing a result: SRM, data quality metrics and alignment with the design. |
| [Patterns of trustworthy experimentation: pre-experiment stage](https://www.microsoft.com/en-us/research/?p=680556) | Microsoft ExP | Practitioner | Hypotheses, metrics and checks to settle before launch, from 14+ years of Microsoft's platform. |
| [Deep dive into variance reduction](https://www.microsoft.com/en-us/research/articles/deep-dive-into-variance-reduction/) | Microsoft ExP | Deep dive | What CUPED actually reduces (the estimator's variance, not the data's) and why that keeps tests trustworthy. |
| [Building confidence in a decision](https://netflixtechblog.com/building-confidence-in-a-decision-8705834e6fd8) | Netflix | Practitioner | Part 5: reading results with judgment beyond the p-value, and checking the causal chain from change to metric. |
| [Decision making at Netflix (A/B testing series, part 1)](https://netflixtechblog.com/decision-making-at-netflix-33065fa06481) | Netflix | Start here | The opening of Netflix's series on how tests inform decisions. The whole series is the best plain-language primer available. |
| [Evaluating the surrogate index using 200 A/B tests at Netflix](https://arxiv.org/abs/2311.11922) | Netflix | Deep dive | Can 14 days of data predict a 63-day effect? Tested across 200 real experiments, with honest recall numbers. |
| [Risk-aware product decisions in A/B tests with multiple metrics](https://engineering.atspotify.com/2024/3/risk-aware-product-decisions-in-a-b-tests-with-multiple-metrics) | Spotify | Deep dive | How to combine success and guardrail metrics into one ship call while keeping error rates under control. |
| [Choosing a sequential testing framework: comparisons and discussions](https://engineering.atspotify.com/2023/3/choosing-sequential-testing-framework-comparisons-and-discussions) | Spotify | Deep dive | Group sequential vs always-valid tests, compared by simulation, and how your data pipeline should drive the choice. |

### 🕸️ Marketplaces & networks

| Read | Source | Level | Why read it |
|---|---|---|---|
| [Balancing network effects, learning effects, and power in experiments](https://careersatdoordash.com/blog/balancing-network-effects-learning-effects-and-power-in-experiments/) | DoorDash | Deep dive | No design wins on bias, learning and power at once. How to choose between switchback, user-split and market-split tests. |
| [Switchback tests and randomized experimentation under network effects](https://careersatdoordash.com/blog/switchback-tests-and-randomized-experimentation-under-network-effects-at-doordash/) | DoorDash | Practitioner | Randomising region-time windows instead of users, and what changes in the analysis when you do. |
| [Using ego-clusters to measure network effects at LinkedIn](https://arxiv.org/abs/1903.08755) | LinkedIn | Deep dive | A simple, scalable cluster design (a person plus their connections) for when treatment spills over to others. |
| [Detecting interference: an A/B test of A/B tests](https://engineering.linkedin.com/blog/2019/06/detecting-interference--an-a-b-test-of-a-b-tests) | LinkedIn | Practitioner | Run a user-level and a cluster-level test side by side to measure how much network effects distort results. |
| [Experimentation in a ridesharing marketplace (part 1 of 3)](https://eng.lyft.com/experimentation-in-a-ridesharing-marketplace-b39db027a66e) | Lyft | Start here | The clearest introduction to interference bias: a toy example where the naive A/B estimate is six times too big. |

### 🔍 Causal beyond A/B

| Read | Source | Level | Why read it |
|---|---|---|---|
| [Experimentation and causal inference at Netflix](https://research.netflix.com/research-area/experimentation-and-causal-inference) | Netflix Research | Practitioner | Netflix's index of papers and posts on quasi-experiments and causal inference when a full A/B test isn't possible. |
| [Computational causal inference](https://arxiv.org/abs/2007.10979) | Netflix | Deep dive | Why causal methods need fast, well-engineered software to work at company scale, and how Netflix approached it. |
| [Using causal inference to improve the Uber user experience](https://www.uber.com/blog/causal-inference-at-uber/) | Uber | Start here | A map of causal methods by situation: messy experiments, non-compliance, mediation and observational data. |
| [CausalML: uplift modeling and causal inference with ML](https://github.com/uber/causalml) | Uber | Deep dive | Open-source library for heterogeneous treatment effects and uplift, with tutorials and industry case studies. |

### 🧭 Decide & share

| Read | Source | Level | Why read it |
|---|---|---|---|
| [Scaling knowledge at Airbnb (Knowledge Repo)](https://medium.com/airbnb-engineering/scaling-knowledge-at-airbnb-875d73eff091) | Airbnb | Start here | Treat analyses like code: reviewed, reproducible and searchable, so findings outlive the slide deck. |
| [How experimental evidence travels through your organization](https://confidence.spotify.com/blog/experimental-evidence) | Spotify Confidence | Practitioner | Where value leaks between test and decision, and why doing the basics well at scale beats sophistication. |
| [Beyond winning: Spotify's experiments with learning framework](https://engineering.atspotify.com/2025/9/spotifys-experiments-with-learning-framework) | Spotify | Practitioner | Moving from 'win rate' to 'learning rate': a successful experiment is one that gives a trustworthy answer. |

### 🏗️ Scale the practice

| Read | Source | Level | Why read it |
|---|---|---|---|
| [How Airbnb democratizes data science with Data University](https://medium.com/airbnb-engineering/3eccc71e073a) | Airbnb | Start here | A company-wide data curriculum, the closest public model for a learning community like this one. |
| [One data science job doesn't fit all](https://cur.at/hSIph4J) | Airbnb (Elena Grewal) | Start here | The analytics, inference and algorithms tracks, and why defining roles this way helped Airbnb hire and grow people. |
| [Democratizing online controlled experiments at Booking.com](https://arxiv.org/abs/1710.08217) | Booking.com | Start here | How Booking made experiments cheap, safe and easy enough that anyone can test an idea, and what that requires. |
| [Engineering for a science-centric experimentation platform](https://arxiv.org/abs/1910.03878) | Netflix | Practitioner | How Netflix built its platform around trust, scale and letting scientists contribute new methods directly. |

### 🤖 AI-era analytics

| Read | Source | Level | Why read it |
|---|---|---|---|
| [Experimentation in generative AI: the C++ team's practices](https://www.microsoft.com/en-us/research/articles/experimentation-in-genai-c-teams-practices-for-continuous-improvement/) | Microsoft ExP | Practitioner | A worked case: experimenting on Copilot features where models, prompts and parameters change all the time. |
| [How to evaluate LLMs: a complete metric framework](https://www.microsoft.com/en-us/research/articles/how-to-evaluate-llms-a-complete-metric-framework/) | Microsoft ExP | Practitioner | Metrics for AI features: usage funnel, response quality, and A/B tests against an overall evaluation criterion. |
| [Unified context-intent embeddings for scalable Text-to-SQL](https://medium.com/pinterest-engineering/unified-context-intent-embeddings-for-scalable-text-to-sql-793635e60aac) | Pinterest | Deep dive | The production Analytics Agent: learning from past analyst queries and ranking by governance signals. Context beats a bigger model. |
| [How we built Text-to-SQL at Pinterest](https://medium.com/pinterest-engineering/how-we-built-text-to-sql-at-pinterest-30bad30dabff) | Pinterest | Practitioner | The first version: retrieval-based table selection and schema-grounded SQL generation. |
| [QueryGPT: natural language to SQL using generative AI](https://www.uber.com/blog/query-gpt/) | Uber | Practitioner | From hackathon to production: workspaces, intent and table agents, and a golden-SQL evaluation set. |

## Add a read or change a stage

1. To add a read, create `library/NN-short-name.md`, where `NN` is the stage number. Start it with the front matter fields listed at the top of [`tools/pa_guide.py`](../tools/pa_guide.py), then write one or two sentences, in your own words, on why it is worth reading. Link to the original; don't copy its text.
2. To change a stage's practices, methods or the explainers it links to, edit its file in `stages/`.
3. From the repository root, run `python3 tools/pa_guide.py && python3 tools/build.py saved`.
4. Publish: `git push origin main main:gh-pages`.

This README is rewritten by `tools/pa_guide.py`, so edit the stage and library files rather than this list.
