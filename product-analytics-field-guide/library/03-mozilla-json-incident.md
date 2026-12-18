---
title: Incident Report: A compiler bug and JSON
source: Mozilla
url: https://blog.mozilla.org/data/2025/12/09/incident-report-a-compiler-bug-and-json/
stage: monitor
type: engineering
level: deep
added: 2026-12
date: 2025
question: How did valid JSON break Firefox telemetry?
focus: Follow the unexpected eight characters from the ingestion alert to the broken builds. The team restored the data flow before it could fully explain the defect.
exercise: Track rejected events by build, release channel and field name. Compare a failing app build with a known good one before interpreting a drop in accepted events.
---

Schema failures reached up to 2% of incoming Firefox for Android Beta telemetry reports. Mozilla traced a strange field name through release builds to a compiler bug.
