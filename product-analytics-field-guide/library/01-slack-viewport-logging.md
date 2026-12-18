---
title: Creating a React Analytics Logging Library
source: Slack
url: https://slack.engineering/creating-a-react-analytics-logging-library/
stage: instrument
type: engineering
level: practitioner
added: 2026-12
date: 2020
question: Did the banner ever reach the screen?
focus: Read the section on smarter impressions. A component appearing in the page structure, crossing the screen edge and staying on screen are three distinct milestones.
exercise: Load a long results page and never scroll. Then scroll down, back up and down again. Decide whether the second appearance counts as another exposure and test the rule.
---

Slack shows how a page can log an impression for a banner below the fold. A browser visibility observer lets the team wait until the banner enters the viewport.
