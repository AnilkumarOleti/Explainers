---
title: Monitoring Anomalies in the Experimentation Platform
source: eBay
url: https://innovation.ebayinc.com/stories/monitoring-anomalies-in-the-experimentation-platform/
stage: monitor
type: engineering
level: practitioner
added: 2026-12
question: Did traffic disappear, or did its experiment tag disappear?
focus: Focus on the anomaly examples. Count how many people reached each step before relying on an aggregate alert about the final reporting table.
exercise: Reconcile eligible, assigned, tagged and analysed users by variant and client version. Mark the first step at which the planned split changes unexpectedly.
---

eBay distinguishes unequal traffic allocation from damaged experiment tags. A reset cookie, a stale configuration cache and a truncated label can produce superficially similar reporting problems.
