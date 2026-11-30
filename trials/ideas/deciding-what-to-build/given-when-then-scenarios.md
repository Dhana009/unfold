---
type: Idea
title: "Given/When/Then scenarios"
description: "Use when writing acceptance criteria that a tool can run as tests. Gherkin writes each scenario as steps: Given the starting state, When the action, Then the expected outcome, in plain language that Cucumber executes."
tags: [gherkin, bdd, acceptance-criteria, cucumber, scenarios]
x-unfold-questions:
  - "How do I write acceptance criteria as Given, When, Then?"
  - "What is Gherkin and what is a feature file?"
  - "How do I turn a business rule into a scenario a tool can run?"
  - "What does the And keyword do in a scenario?"
  - "What is behaviour-driven development with Gherkin scenarios?"
  - "What is the difference between a Scenario and a Scenario Outline?"
  - "Where do I put the starting state of a scenario?"
  - "How do I run the same scenario with several sets of values?"
  - "Can product owners read executable specifications written in plain language?"
  - "What goes in the Then step of a scenario?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T15:30:00Z" }
sources:
  - id: gherkin
    resource: https://cucumber.io/docs/gherkin/reference/
    title: "Cucumber: Gherkin reference"
x-unfold-trial-role: lookalike
x-unfold-lookalike-of: deciding-what-to-build/one-clear-sentence.md
---

## What it says

Gherkin is the plain-language format that Cucumber runs, used in behaviour-driven development. A `.feature` file holds a Feature and its Scenarios; each scenario is a list of steps:[^gherkin]

- **Given** puts the system in a known starting state;
- **When** describes the action or event;
- **Then** describes the expected outcome, an observable result;
- **And** and **But** continue the previous step.

## More than one example

A **Scenario Outline** (also called Scenario Template) runs the same steps once for each row of its **Examples** table.[^gherkin]

[^gherkin]: Cucumber: Gherkin reference
