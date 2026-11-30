---
type: Idea
title: "Service level objectives and error budgets"
description: "Use when deciding how reliable a service must be and when to slow releases. Measure an indicator (SLI), set a target for it (SLO) below 100%; the gap is an error budget the team may spend on change, and releases slow when it runs out."
tags: [sre, slo, sli, sla, reliability]
x-unfold-questions:
  - "What is an error budget?"
  - "How reliable should our system be, and is 100% the right target?"
  - "What is the difference between an SLI, an SLO and an SLA?"
  - "When should we stop shipping features and work on reliability?"
  - "How do product and operations teams agree on how fast to release?"
  - "Which indicators should we measure for a request-serving system?"
  - "Why is a 100% reliability target a bad idea for our product?"
  - "What happens when a team has used up its allowed failures for the quarter?"
  - "How do we turn the service is fast enough into a number with a target?"
  - "What is a service level agreement, and what happens when it is missed?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T15:30:00Z" }
sources:
  - id: sre-ch4
    resource: https://sre.google/sre-book/service-level-objectives/
    title: "Site Reliability Engineering (Google), ch. 4: Service Level Objectives"
  - id: sre-ch3
    resource: https://sre.google/sre-book/embracing-risk/
    title: "Site Reliability Engineering (Google), ch. 3: Embracing Risk"
x-unfold-trial-role: lookalike
x-unfold-lookalike-of: knowing-it-works/goal-signal-metric.md
---

## What it says

- **SLI** (service level indicator): a carefully defined measure of the service, such as request latency, error rate or availability.[^sre-ch4]
- **SLO** (service level objective): a target value or range for an SLI.[^sre-ch4]
- **SLA** (service level agreement): a contract with users that states the consequences of meeting or missing the SLOs it contains.[^sre-ch4]

## The error budget

"100% is probably never the right reliability target": it is more reliability than users want or notice.[^sre-ch3] The SLO sets an error budget, the failures it still allows in a quarter; as long as budget remains, new releases can be pushed, and when it is spent, releases are temporarily halted. Product development and SRE define the budget together, so it gives both teams a common incentive to balance change against reliability.[^sre-ch3]

[^sre-ch4]: Site Reliability Engineering (Google), ch. 4: Service Level Objectives
[^sre-ch3]: Site Reliability Engineering (Google), ch. 3: Embracing Risk
