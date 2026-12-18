---
title: Changing the Wheels on a Moving Bus — Spotify’s Event Delivery Migration
source: Spotify
url: https://engineering.atspotify.com/2021/10/changing-the-wheels-on-a-moving-bus-spotify-event-delivery-migration
stage: instrument
type: engineering
level: practitioner
added: 2026-12
date: 2021
question: Was a step lost, or is the phone offline?
focus: Start with the data loss section, then client resends. Look for the role of message identifiers when an event travels more than once.
exercise: Save a listing offline, reconnect and force a retry. Verify that one save survives, its original timestamp is intact and the final funnel uses the correct order.
---

A missing event can break an entire journey. Spotify explains how retrying offline events recovered data while introducing duplicates that could arrive days apart.
