# 🧭 The Product Analytics Field Guide

**Read it here: https://anilkumaroleti.github.io/Explainers/product-analytics-field-guide/**

Follow a raw event through nine stages of product analytics. Explore the practices at each stage and 84 hand-picked reads from teams that do product analytics well. On the page you can tick the practices your team already follows to see where to start, and filter by reading list, stage, level and type.

[Editor’s picks](https://anilkumaroleti.github.io/Explainers/product-analytics-field-guide/#picks) · [Reads with exercises](https://anilkumaroleti.github.io/Explainers/product-analytics-field-guide/#exercises) · [Full library](https://anilkumaroleti.github.io/Explainers/product-analytics-field-guide/#library)

## The stages

1. 📡 **Instrument**: Can we trust what we collect? (17 reads, [stage file](stages/01-instrument.md))
2. 🎯 **Define**: What does success mean? (11 reads, [stage file](stages/02-define.md))
3. 🩺 **Monitor & diagnose**: What changed, and why? (7 reads, [stage file](stages/03-monitor.md))
4. 🧪 **Experiment**: Did it actually work? (16 reads, [stage file](stages/04-experiment.md))
5. 🕸️ **Marketplaces & networks**: When does a simple A/B test lie? (8 reads, [stage file](stages/05-marketplace.md))
6. 🔍 **Causal beyond A/B**: What if we can't randomise? (6 reads, [stage file](stages/06-causal.md))
7. 🧭 **Decide & share**: How does evidence become a decision? (5 reads, [stage file](stages/07-decide.md))
8. 🏗️ **Scale the practice**: How do the best teams organise? (6 reads, [stage file](stages/08-scale.md))
9. 🤖 **AI-era analytics**: What changes when AI writes the SQL? (8 reads, [stage file](stages/09-ai.md))

## The library

### 📡 Instrument

| Read | Source | Level | Why read it |
|---|---|---|---|
| [Data Quality Score: the next chapter of data quality at Airbnb](https://medium.com/airbnb-engineering/data-quality-score-the-next-chapter-of-data-quality-at-airbnb-851dccda19c3) | Airbnb | Practitioner | From enforcement to incentives: a score on every data asset that tells producers what to fix and consumers what to trust. |
| [Data Quality at Airbnb, Part 2: A New Gold Standard](https://medium.com/airbnb-engineering/data-quality-at-airbnb-870d03080469) | Airbnb | Practitioner | How Airbnb certified its most important tables (Midas) and made certified data visible everywhere people work. |
| [Plan your taxonomy (data planning playbook)](https://amplitude.com/docs/data/data-planning-playbook) | Amplitude Docs | Practitioner | A step-by-step method: business objectives, then key metrics, then events and properties, with naming and deprecation rules. |
| [Best practices for creating or evolving your analytics tracking](https://amplitude.com/blog/analytics-tracking-practices) | Amplitude | Start here | Start from goals, keep environments separate, enforce the plan and give it an owner. The basics most teams skip. |
| [Reliably measure full-session analytics and telemetry](https://developer.chrome.com/docs/modern-web-guidance/guides/performance/full-session-analytics) | Chrome for Developers | Practitioner | A browser may skip the page unload callback, especially on mobile. Chrome’s worked example shows how to queue a session summary and update it while the visit is still in progress. |
| [Product analytics event instrumentation best practices](https://launchdarkly.com/docs/guides/metrics/pa-event-instrumentation) | LaunchDarkly | Start here | Short and practical: events should answer questions, and the taxonomy belongs in a shared, version-controlled document. |
| [Data Quality: Fundamental Building Blocks for Trustworthy A/B testing Analysis](https://www.microsoft.com/en-us/research/articles/data-quality-fundamental-building-blocks-for-trustworthy-a-b-testing-analysis/) | Microsoft ExP | Start here | Microsoft puts five checks within reach of the analyst reading a test. Missing fields, invalid values, failed joins, duplicate records and delivery lag can each undermine an otherwise persuasive result. |
| [Trustworthy Experimentation Under Telemetry Loss](https://arxiv.org/pdf/1903.12470) | Microsoft Research | Deep dive | A new survey appeared to improve Skype ratings by 8% because some treatment clients failed to send poor ratings. After the fix, the repeat test found no statistically significant difference. |
| [Two Days, or How Long Until the Data is In](https://blog.mozilla.org/data/2017/09/19/two-days-or-how-long-until-the-data-is-in/) | Mozilla | Start here | Closing a laptop can postpone a whole batch of events. In Mozilla’s 2017 Firefox example, two days was a practical wait for roughly 95% coverage, with exceptions after holidays. |
| [How do we preserve the integrity of business metrics while safeguarding our users privacy choice?](https://blog.mozilla.org/data/2024/12/06/how-do-we-preserve-the-integrity-of-business-metrics-while-safeguarding-our-users-privacy-choice/) | Mozilla | Practitioner | After users request deletion, a fresh calculation can yield fewer installs. Mozilla’s example keeps the historical aggregate stable while leaving some installs unattributed when adding a new channel breakdown. |
| [Introducing Impressions at Netflix (Part 1)](https://netflixtechblog.com/introducing-impressions-at-netflix-e2b67c88c9fb) | Netflix | Practitioner | Netflix preserves which titles appeared, where they appeared and which profile saw them. That history helps distinguish a title someone passed over from one they never encountered. |
| [Delivering billions of messages exactly once](https://www.twilio.com/en-us/blog/insights/exactly-once-delivery) | Segment | Deep dive | A server can store an event and lose the acknowledgement, prompting a second delivery. Segment explains how a stable message ID and a finite window define which duplicates it can catch. |
| [Creating a React Analytics Logging Library](https://slack.engineering/creating-a-react-analytics-logging-library/) | Slack | Practitioner | Slack shows how a page can log an impression for a banner below the fold. A browser visibility observer lets the team wait until the banner enters the viewport. |
| [Users and identity stitching](https://docs.snowplow.io/docs/modeling-your-data/modeling-your-data-with-dbt/package-features/identity-stitching/) | Snowplow | Practitioner | Snowplow shows how its standard identity map assigns a browser identifier to the latest signed-in user. On a shared device that choice can change who gets credit for earlier activity. |
| [Changing the Wheels on a Moving Bus — Spotify’s Event Delivery Migration](https://engineering.atspotify.com/2021/10/changing-the-wheels-on-a-moving-bus-spotify-event-delivery-migration) | Spotify | Practitioner | A missing event can break an entire journey. Spotify explains how retrying offline events recovered data while introducing duplicates that could arrive days apart. |
| [Automating Mobile Event Verification](https://medium.com/swiggy-bytes/automating-mobile-event-verification-1d840f39d300) | Swiggy | Practitioner | Swiggy turned its mobile event specifications into executable checks. The team reports 12 bugs found, including missing events and platform differences, and a 66% reduction in QA regression time. |
| [How Uber Standardized Mobile Analytics for Cross-Platform Insights](https://www.uber.com/us/en/blog/how-uber-standardized-mobile-analytics/) | Uber | Practitioner | Uber counted an impression when at least half the view stayed visible for more than 500 milliseconds. That rule cut recorded transient impressions by up to 30%, enough to move a click-through rate without changing a single click. |

### 🎯 Define

| Read | Source | Level | Why read it |
|---|---|---|---|
| [GMV retention: the marketplace metric most ignore](https://a16z.com/gmv-retention-the-marketplace-metric-most-ignore/) | a16z | Practitioner | Why cohort GMV retention separates a 'layer cake' marketplace from a leaky bucket, with a template and benchmarks. |
| [The marketplace glossary](https://a16z.com/the-marketplace-glossary/) | a16z | Start here | Plain definitions of liquidity, network effects and search friction, the shared vocabulary for a C2C analytics team. |
| [13 metrics for marketplace companies](https://a16z.com/13-metrics-for-marketplace-companies/) | a16z | Start here | The standard checklist for two-sided businesses: GMV vs revenue, take rate, match rate, market depth, cohorts. |
| [How Airbnb achieved metric consistency at scale (Minerva, part 1)](https://medium.com/airbnb-engineering/how-airbnb-achieved-metric-consistency-at-scale-f23cc53dea70) | Airbnb | Practitioner | Why Airbnb built one metrics platform so every dashboard and experiment computes the same number the same way. |
| [The North Star Playbook](https://amplitude.com/books/north-star/about-north-star-framework) | Amplitude | Start here | The original guide to choosing one metric of customer value and the input metrics teams can move day to day. |
| [How Duolingo reignited user growth](https://www.lennysnewsletter.com/p/how-duolingo-reignited-user-growth) | Lenny’s Newsletter (Jorge Mazal) | Practitioner | Duolingo’s former product chief reconstructs how a model of users moving between activity states shifted attention toward retaining current users. It also shows why a lever can matter more for daily than monthly activity. |
| [Click Modeling for eCommerce](https://innovation.ebayinc.com/stories/click-modeling-for-ecommerce/) | eBay | Start here | Two shoppers can click the same result and leave for entirely different reasons. eBay explains how comparing competing offers changes the meaning of a click, and why bids and purchases help interpret it. |
| [Measuring the User Experience on a Large Scale: User-Centered Metrics for Web Applications](https://research.google/pubs/measuring-the-user-experience-on-a-large-scale-user-centered-metrics-for-web-applications/) | Google Research | Start here | Google’s HEART paper gives teams a way to move from a user goal to observable signals and then to a metric. Task success and satisfaction can reveal improvements that a click count misses. |
| [North Star framework vs KPI tree](https://mixpanel.com/blog/north-star-framework-vs-kpi-tree/) | Mixpanel | Practitioner | A useful split between algebraic metric trees (exact maths) and hypothesis trees (bets you test), and when to use each. |
| [A Dirty Dozen: twelve common metric interpretation pitfalls](https://www.microsoft.com/en-us/research/uploads/prod/2020/08/2017-08-KDDMetricInterpretationPitfalls.pdf) | Microsoft | Practitioner | Twelve ways a correct metric still misleads, plus a taxonomy of metric types (data quality, goal, guardrail, local). |
| [A Quantitative Approach to Product Market Fit](https://tribecap.co/essays/a-quantitative-approach-to-product-market-fit) | Tribe Capital | Practitioner | Growth accounting reconciles revenue movement to new customers, returning customers, expansion, contraction and churn. The same net increase can be sustained by very different buyer behaviour. |

### 🩺 Monitor & diagnose

| Read | Source | Level | Why read it |
|---|---|---|---|
| [Monitoring Anomalies in the Experimentation Platform](https://innovation.ebayinc.com/stories/monitoring-anomalies-in-the-experimentation-platform/) | eBay | Practitioner | eBay distinguishes unequal traffic allocation from damaged experiment tags. A reset cookie, a stale configuration cache and a truncated label can produce superficially similar reporting problems. |
| [Analyzing anomalies with ThirdEye](https://engineering.linkedin.com/blog/2020/analyzing-anomalies-with-thirdeye) | LinkedIn | Practitioner | What happens after the alert: dimension drill-downs, related metrics and events to find why a number moved. |
| [Introducing ThirdEye: LinkedIn's business-wide monitoring platform](https://engineering.linkedin.com/blog/2019/01/introducing-thirdeye--linkedins-business-wide-monitoring-platfor) | LinkedIn | Practitioner | Anomaly detection and root-cause analysis treated as one loop, across every business metric. |
| [Investigating a Drop in User Engagement: Answers](https://www.thoughtspot.com/sql-tutorial/a-drop-in-user-engagement-answers) | ThoughtSpot (Mode) | Start here | In this training case a broad engagement decline narrows to established users, phones and digest-email clicks. The analysis stops at a precise engineering question while the underlying cause remains open. |
| [Incident Report: A compiler bug and JSON](https://blog.mozilla.org/data/2025/12/09/incident-report-a-compiler-bug-and-json/) | Mozilla | Deep dive | Schema failures reached up to 2% of incoming Firefox for Android Beta telemetry reports. Mozilla traced a strange field name through release builds to a compiler bug. |
| [Analyzing Metric Changes Part V: Mix Shift](https://articles.sequoiacap.com/metrics-mix-shift) | Sequoia Capital | Start here | Sequoia changes the weights of two user groups while keeping their behaviour fixed, then reverses the exercise. It gives a quick way to separate a change in who showed up from a change in what they did. |
| [Bot or Not? Identifying “fake” traffic on Wikipedia](https://diff.wikimedia.org/2020/10/05/bot-or-not-identifying-fake-traffic-on-wikipedia/) | Wikimedia Foundation | Start here | An implausible entry in Wikipedia’s most-read list exposed a weakness in treating every undeclared crawler as a person. The examples show how a few automated sources can distort a ranking. |

### 🧪 Experiment

| Read | Source | Level | Why read it |
|---|---|---|---|
| [Designing experimentation guardrails](https://medium.com/airbnb-engineering/designing-experimentation-guardrails-ed6a976ec669) | Airbnb | Practitioner | Three guardrails (impact, power, stat-sig negative) that stop one team's win from becoming another team's loss. |
| [Improving experimental power through CUPAC](https://careersatdoordash.com/blog/improving-experimental-power-through-control-using-predictions-as-covariate-cupac/) | DoorDash | Deep dive | CUPED with an ML prediction as the covariate. DoorDash cut switchback test length by more than a quarter. |
| [Sharpening the blur: removing dilution to maximize experiment power](https://careersatdoordash.com/?p=12409) | DoorDash | Practitioner | The free win most teams miss: assign and log only users the change can affect. Dilution can double test length. |
| [Significance Testing for Ratio Metrics in Experiments](https://innovation.ebayinc.com/stories/significance-testing-for-ratio-metrics-in-experiments/) | eBay | Deep dive | eBay starts with average selling price and works through zero purchases, heavy spenders and repeated transactions. The same denominator and uncertainty questions appear in conversion and defect rates. |
| [Reducing experiment duration with predicted control variates](https://www.etsy.com/codeascraft/reducing-experiment-duration-with-predicted-control-variates) | Etsy | Deep dive | A marketplace's path from CUPED to CUPAC, with the pipeline and the measured variance reductions. |
| [Mitigating the winner’s curse in online experiments](https://www.etsy.com/codeascraft/mitigating-the-winners-curse-in-online-experiments) | Etsy | Deep dive | Choosing winners by their observed lift also selects for good luck. Etsy uses past experiments and the precision of each result to estimate how much of the reported gain is likely to persist. |
| [Trustworthy Online Controlled Experiments (book site)](https://experimentguide.com/) | Kohavi, Tang & Xu | Start here | The reference book on A/B testing, by leaders from Microsoft, Google and LinkedIn. Chapter 1 is free on the site. |
| [Diagnosing Sample Ratio Mismatch in A/B Testing](https://www.microsoft.com/en-us/research/articles/diagnosing-sample-ratio-mismatch-in-a-b-testing/) | Microsoft ExP | Start here | An MSN carousel appeared to reduce engagement. It had actually made some people active enough to trigger a bot filter, and restoring them to the analysis reversed the result. |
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
| [Reducing Interference Bias in Online Marketplace Experiments Using Cluster Randomization: Evidence from a Pricing Meta-experiment on Airbnb](https://pubsonline.informs.org/doi/10.1287/mnsc.2020.01157) | Management Science (Holtz et al.) | Deep dive | Airbnb tested two ways to assign a fee change. In this experiment, the published study attributed at least 20% of the individual-randomisation effect estimate to interference that grouping similar listings removed. |
| [From data to insights: segmenting Airbnb’s supply](https://airbnb.tech/data/from-data-to-insights-segmenting-airbnbs-supply/) | Airbnb | Practitioner | Two homes can each be available about 30% of the year and serve very different trips. Airbnb adds the length and timing of available stretches to distinguish supply that an average collapses together. |
| [Balancing network effects, learning effects, and power in experiments](https://careersatdoordash.com/blog/balancing-network-effects-learning-effects-and-power-in-experiments/) | DoorDash | Deep dive | No design wins on bias, learning and power at once. How to choose between switchback, user-split and market-split tests. |
| [Switchback tests and randomized experimentation under network effects](https://careersatdoordash.com/blog/switchback-tests-and-randomized-experimentation-under-network-effects-at-doordash/) | DoorDash | Practitioner | Randomising region-time windows instead of users, and what changes in the analysis when you do. |
| [The Design of A/B Tests in an Online Marketplace](https://innovation.ebayinc.com/stories/the-design-of-a-b-tests-in-an-online-marketplace/) | eBay | Practitioner | eBay considers a price recommendation that could divert buyers from one seller to another. Assigning whole product categories together can contain those spillovers, at the cost of fewer independent observations. |
| [Using ego-clusters to measure network effects at LinkedIn](https://arxiv.org/abs/1903.08755) | LinkedIn | Deep dive | A simple, scalable cluster design (a person plus their connections) for when treatment spills over to others. |
| [Detecting interference: an A/B test of A/B tests](https://engineering.linkedin.com/blog/2019/06/detecting-interference--an-a-b-test-of-a-b-tests) | LinkedIn | Practitioner | Run a user-level and a cluster-level test side by side to measure how much network effects distort results. |
| [Experimentation in a ridesharing marketplace (part 1 of 3)](https://eng.lyft.com/experimentation-in-a-ridesharing-marketplace-b39db027a66e) | Lyft | Start here | The clearest introduction to interference bias: a toy example where the naive A/B estimate is six times too big. |

### 🔍 Causal beyond A/B

| Read | Source | Level | Why read it |
|---|---|---|---|
| [Leveraging Causal Inference to Generate Accurate Forecasts](https://careersatdoordash.com/blog/leveraging-causal-inference-to-generate-accurate-forecasts/) | DoorDash | Practitioner | DoorDash used time-zone boundaries to tease apart the effects of earlier sunsets and Halloween on orders. A second case compares areas with different exposure to tax refunds to estimate their effect on orders. |
| [Experimentation and causal inference at Netflix](https://research.netflix.com/research-area/experimentation-and-causal-inference) | Netflix Research | Practitioner | Netflix's index of papers and posts on quasi-experiments and causal inference when a full A/B test isn't possible. |
| [Computational causal inference](https://arxiv.org/abs/2007.10979) | Netflix | Deep dive | Why causal methods need fast, well-engineered software to work at company scale, and how Netflix approached it. |
| [How to Accurately Test Significance with Difference in Difference Models](https://engineering.atspotify.com/2023/9/how-to-accurately-test-significance-with-difference-in-difference-models) | Spotify | Deep dive | Spotify simulates a world with no treatment effect and still finds false wins when adjacent days move together. It compares averaging, clustering and permutation tests for difference-in-differences analyses. |
| [Using causal inference to improve the Uber user experience](https://www.uber.com/blog/causal-inference-at-uber/) | Uber | Start here | A map of causal methods by situation: messy experiments, non-compliance, mediation and observational data. |
| [CausalML: uplift modeling and causal inference with ML](https://github.com/uber/causalml) | Uber | Deep dive | Open-source library for heterogeneous treatment effects and uplift, with tutorials and industry case studies. |

### 🧭 Decide & share

| Read | Source | Level | Why read it |
|---|---|---|---|
| [Scaling knowledge at Airbnb (Knowledge Repo)](https://medium.com/airbnb-engineering/scaling-knowledge-at-airbnb-875d73eff091) | Airbnb | Start here | Treat analyses like code: reviewed, reproducible and searchable, so findings outlive the slide deck. |
| [Understanding the collective impact of experiments](https://www.etsy.com/codeascraft/understanding-the-collective-impact-of-experiments) | Etsy | Practitioner | Search, ads and recommendations can compete for the same purchase. Etsy reserved users through the quarter, then split that group to compare the bundle of launches with the earlier product. |
| [Data Is An Art, Not Just A Science—And Storytelling Is The Key](https://shopify.engineering/data-storytelling-shopify) | Shopify | Start here | Shopify shows how to fit the question, finding, chart and recommendation on a page with a route to the full analysis. The worked example gives analysts a format they can reuse in a review. |
| [How experimental evidence travels through your organization](https://confidence.spotify.com/blog/experimental-evidence) | Spotify Confidence | Practitioner | Where value leaks between test and decision, and why doing the basics well at scale beats sophistication. |
| [Beyond winning: Spotify's experiments with learning framework](https://engineering.atspotify.com/2025/9/spotifys-experiments-with-learning-framework) | Spotify | Practitioner | Moving from 'win rate' to 'learning rate': a successful experiment is one that gives a trustworthy answer. |

### 🏗️ Scale the practice

| Read | Source | Level | Why read it |
|---|---|---|---|
| [How Airbnb democratizes data science with Data University](https://medium.com/airbnb-engineering/3eccc71e073a) | Airbnb | Start here | A company-wide data curriculum, the closest public model for a learning community like this one. |
| [One data science job doesn't fit all](https://cur.at/hSIph4J) | Airbnb (Elena Grewal) | Start here | The analytics, inference and algorithms tracks, and why defining roles this way helped Airbnb hire and grow people. |
| [Democratizing online controlled experiments at Booking.com](https://arxiv.org/abs/1710.08217) | Booking.com | Start here | How Booking made experiments cheap, safe and easy enough that anyone can test an idea, and what that requires. |
| [Scaling Experimentation Quality at Booking.com](https://booking.ai/scaling-experimentation-quality-at-booking-com-726152ee4ef0) | Booking.com | Practitioner | Booking.com’s initial dashboard showed that 80% of experiments lacked a power calculation. The team separated design, execution and decision quality and put feedback inside its testing workflow. |
| [Starting an Analytics Org From Scratch — Lessons From a Decade at DoorDash](https://review.firstround.com/starting-an-analytics-org-from-scratch-lessons-from-a-decade-at-doordash/) | First Round Review (Jessica Lachs) | Start here | DoorDash’s analytics leader looks back at the work of creating data, making it usable and helping people act on it. Each bottleneck implied a different hiring decision as the company grew. |
| [Engineering for a science-centric experimentation platform](https://arxiv.org/abs/1910.03878) | Netflix | Practitioner | How Netflix built its platform around trust, scale and letting scientists contribute new methods directly. |

### 🤖 AI-era analytics

| Read | Source | Level | Why read it |
|---|---|---|---|
| [How Etsy Uses LLMs to Improve Search Relevance](https://www.etsy.com/codeascraft/how-etsy-uses-llms-to-improve-search-relevance) | Etsy | Practitioner | Etsy uses human judgements to calibrate a language model that labels query–listing pairs. Its three relevance levels give search teams a second way to evaluate results alongside clicks. |
| [Evaluating Enterprise Analytics Agents: An End-to-End, Trace-Backed Methodology](https://arxiv.org/abs/2609.09182) | arXiv (Kolli et al.) | Deep dive | In an internal marketplace study, one agent configuration changed its table set or interpretation across repeated runs on 41 of 50 questions. The authors show how to inspect the steps behind the answer. |
| [Experimentation in generative AI: the C++ team's practices](https://www.microsoft.com/en-us/research/articles/experimentation-in-genai-c-teams-practices-for-continuous-improvement/) | Microsoft ExP | Practitioner | A worked case: experimenting on Copilot features where models, prompts and parameters change all the time. |
| [How to evaluate LLMs: a complete metric framework](https://www.microsoft.com/en-us/research/articles/how-to-evaluate-llms-a-complete-metric-framework/) | Microsoft ExP | Practitioner | Metrics for AI features: usage funnel, response quality, and A/B tests against an overall evaluation criterion. |
| [Inside OpenAI’s in-house data agent](https://openai.com/index/inside-our-in-house-data-agent/) | OpenAI | Practitioner | OpenAI describes curating reference questions and hand-written SQL, running the agent’s query and comparing the results. The grader considers both query logic and returned data so equivalent SQL can pass. |
| [Unified context-intent embeddings for scalable Text-to-SQL](https://medium.com/pinterest-engineering/unified-context-intent-embeddings-for-scalable-text-to-sql-793635e60aac) | Pinterest | Deep dive | The production Analytics Agent: learning from past analyst queries and ranking by governance signals. Context beats a bigger model. |
| [How we built Text-to-SQL at Pinterest](https://medium.com/pinterest-engineering/how-we-built-text-to-sql-at-pinterest-30bad30dabff) | Pinterest | Practitioner | The first version: retrieval-based table selection and schema-grounded SQL generation. |
| [QueryGPT: natural language to SQL using generative AI](https://www.uber.com/blog/query-gpt/) | Uber | Practitioner | From hackathon to production: workspaces, intent and table agents, and a golden-SQL evaluation set. |

## Add a read or change a stage

1. To add a read, create `library/NN-short-name.md`, where `NN` is the stage number. Start it with the front matter fields listed at the top of [`tools/pa_guide.py`](../tools/pa_guide.py), then write one or two sentences, in your own words, on why it is worth reading. Link to the original; don't copy its text.
   Optional fields include `date` for a publication or update label and `pick` for a positive reading-order number. Add `question`, `focus` and `exercise` together to give readers a question to expand, a passage to look for and a practical check to try.
2. To change a stage's practices, methods or the explainers it links to, edit its file in `stages/`.
3. From the repository root, run `python3 tools/pa_guide.py && python3 tools/build.py saved`.
4. Publish: `git push origin main main:gh-pages`.

This README is rewritten by `tools/pa_guide.py`, so edit the stage and library files rather than this list.
