---
number: 3
id: monitor
name: Monitor & diagnose
question: What changed, and why?
icon: 🩺
explainers: sneaky-average
---

Dashboards tell you a number moved. Diagnosis tells you whether it matters and where it came from. Mature teams automate the first and make the second a repeatable routine.

## Best practices

- Check the data before the business: tracking changes, pipeline delays and bot traffic explain many 'drops'.
- Separate mix shift from real change: a total can fall while every segment holds steady.
- Decompose a metric along its tree and its dimensions to find which branch and which slice moved.
- Line up metric changes with the event calendar: launches, experiments, holidays, outages, marketing.
- Alert on what people will act on, with seasonality built in, and tune alerts from feedback to cut false alarms.

## Methods and tools

- Anomaly detection with seasonality
- Dimension drill-down / contribution analysis
- Mix-shift (Simpson's) checks
- Change-event correlation
- Metric runbooks
