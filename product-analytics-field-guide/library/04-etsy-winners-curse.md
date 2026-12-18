---
title: Mitigating the winner’s curse in online experiments
source: Etsy
url: https://www.etsy.com/codeascraft/mitigating-the-winners-curse-in-online-experiments
stage: experiment
type: engineering
level: deep
added: 2026-12
date: 2022
question: Why do winning tests disappoint after launch?
focus: Study the distribution of historical results and the two examples with different precision. Judge whether the past experiments are comparable to the new feature.
exercise: Take the last ten launches with independent follow-up data. Compare the original lift, a conservative forecast and the later estimate, keeping the population and metric fixed.
---

Choosing winners by their observed lift also selects for good luck. Etsy uses past experiments and the precision of each result to estimate how much of the reported gain is likely to persist.
