---
number: 1
id: instrument
name: Instrument
question: Can we trust what we collect?
icon: 📡
explainers: 
---

Every later answer inherits the quality of the events underneath it. Teams that do this well treat tracking like code: planned from questions, named consistently, reviewed, tested and owned.

## Best practices

- Start from the decisions and metrics, then work back to the events you need. Don't track everything 'just in case'.
- Keep one versioned tracking plan: event names, when each fires, required properties and an owner.
- Use one naming convention (object + past-tense action, e.g. `listing_published`) and one set of property names across web, app and backend.
- Keep dev and test traffic out of production data, and validate events in CI before they ship.
- Certify the core tables and give every dataset a visible quality signal, so people know what to trust.

## Methods and tools

- Tracking plan
- Event taxonomy
- Data contracts
- Schema validation in CI
- Certified ('gold') tables
- Data quality scores
