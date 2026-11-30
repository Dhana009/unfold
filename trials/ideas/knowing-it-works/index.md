# Knowing it works

Counting only what shows the result, and acting on it.

## Idea

* [Service level objectives and error budgets](error-budgets.md) - Use when deciding how reliable a service must be and when to slow releases. Measure an indicator (SLI), set a target for it (SLO) below 100%; the gap is an error budget the team may spend on change, and releases slow when it runs out.
* [Goal → signal → metric](goal-signal-metric.md) - Use when choosing what to count to know whether something works. Go in order: the goal (no number), the signal (how you would know), then the metric that stands in for the signal; look at the result, not the tool's own activity.
* [Goodhart's law](goodharts-law.md) - Use when a number is about to become a target that people are judged or rewarded by. When a measure becomes a target, it ceases to be a good measure, because people move the number instead of what it stood for.
