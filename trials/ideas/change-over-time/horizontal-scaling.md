---
type: Idea
title: "Horizontal scaling"
description: "Use when a service must handle more traffic or data. Scaling out adds more machines that share the load; scaling up gives one machine more CPU and memory, up to that machine's limit."
tags: [scalability, scale-out, scale-up, load-balancing, capacity]
x-unfold-questions:
  - "What is horizontal scaling?"
  - "Our web service slows down at peak traffic; should we add servers or buy a bigger one?"
  - "What is the difference between scaling out and scaling up?"
  - "Why should servers keep no user session in memory if we plan to add more of them?"
  - "What is vertical scaling and what is its limit?"
  - "How do we handle ten times more requests per second?"
  - "Should a load balancer spread requests across many machines?"
  - "Is adding more CPU and memory to one database server enough forever?"
  - "What does stateless mean for a web server?"
  - "How does the load get shared across a cluster of nodes?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T15:30:00Z" }
sources:
  - id: wiki-scalability
    resource: https://en.wikipedia.org/wiki/Scalability
    title: "Wikipedia: Scalability, \"Horizontal or scale out\" and \"Vertical or scale up\""
x-unfold-trial-role: lookalike
x-unfold-lookalike-of: change-over-time/scale.md
---

## What it says

A system is scalable when it can handle a growing amount of work by adding resources.[^wiki-scalability]

- **Scaling out (horizontal):** add more machines, or nodes, and spread the work across them, for example with a load balancer in front of several web servers.[^wiki-scalability]
- **Scaling up (vertical):** give one machine more resources, such as CPU and memory. It is simpler, but one machine has a ceiling.[^wiki-scalability]

## Applied

To scale out, any machine must be able to serve any request, so a web server keeps no user's session in its own memory: it is stateless, and the state lives in a shared store.

[^wiki-scalability]: Wikipedia: Scalability, "Horizontal or scale out" and "Vertical or scale up"
