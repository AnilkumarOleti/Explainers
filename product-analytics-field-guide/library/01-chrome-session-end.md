---
title: Reliably measure full-session analytics and telemetry
source: Chrome for Developers
url: https://developer.chrome.com/docs/modern-web-guidance/guides/performance/full-session-analytics
stage: instrument
type: guide
level: practitioner
added: 2026-12
date: Updated 2026
question: Why do short mobile visits vanish?
focus: Compare the session-duration example with its browser fallback. Check browser support before adopting the implementation. A missing final message does not establish that the visit lasted zero seconds.
exercise: Compare page starts with received summaries for back navigation, closing the tab and switching apps. Break the gap down by browser and operating system.
---

A browser may skip the page unload callback, especially on mobile. Chrome’s worked example shows how to queue a session summary and update it while the visit is still in progress.
