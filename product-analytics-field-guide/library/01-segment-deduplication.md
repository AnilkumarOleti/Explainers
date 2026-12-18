---
title: Delivering billions of messages exactly once
source: Segment
url: https://www.twilio.com/en-us/blog/insights/exactly-once-delivery
stage: instrument
type: engineering
level: deep
added: 2026-12
date: 2017
question: What does “exactly once” promise?
focus: Read the simple deduplication algorithm before the architecture. A retry must keep its old ID. A new action needs a fresh one.
exercise: Send the same purchase message twice within the window, then once after it expires. Compare both event counts with distinct orders in the transaction ledger.
---

A server can store an event and lose the acknowledgement, prompting a second delivery. Segment explains how a stable message ID and a finite window define which duplicates it can catch.
