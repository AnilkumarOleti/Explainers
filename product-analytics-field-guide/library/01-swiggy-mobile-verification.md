---
title: Automating Mobile Event Verification
source: Swiggy
url: https://medium.com/swiggy-bytes/automating-mobile-event-verification-1d840f39d300
stage: instrument
type: engineering
level: practitioner
added: 2026-12
date: 2024
pick: 3
question: Can a checkout test catch a missing event?
focus: Look at the event contract and payload validators. Swiggy routed test traffic to a mock server. Automating the checks in the build pipeline was still on the roadmap.
exercise: Replay the same cart edit on iOS and Android. Check that each action fires once, preserves the item ID and sends the quantity after the edit.
---

Swiggy turned its mobile event specifications into executable checks. The team reports 12 bugs found, including missing events and platform differences, and a 66% reduction in QA regression time.
