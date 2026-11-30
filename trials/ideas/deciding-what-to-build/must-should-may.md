---
type: Idea
title: "MUST, SHOULD and MAY"
description: "Use when a specification needs to say how strict each requirement is. RFC 2119 defines the keywords: MUST is absolute, SHOULD may be ignored only with good reason, MAY is truly optional; they carry this meaning only in capitals."
tags: [rfc-2119, specifications, keywords, interoperability]
x-unfold-questions:
  - "What do MUST, SHOULD and MAY mean in a specification?"
  - "What is RFC 2119?"
  - "How do I mark a requirement as optional in a protocol spec?"
  - "When can an implementation ignore a RECOMMENDED behaviour?"
  - "What is the difference between MUST NOT and SHOULD NOT?"
  - "Are REQUIRED and SHALL the same as MUST?"
  - "Why are these keywords written in capital letters?"
  - "Do I use these keywords everywhere or only where interoperability needs them?"
  - "How strict is a RECOMMENDED item in a standard?"
  - "Does an implementation without an OPTIONAL feature still have to work with one that has it?"
generated: { by: "claude-code/claude-opus-5-5", at: "2026-11-30T15:30:00Z" }
sources:
  - id: rfc2119
    resource: https://www.rfc-editor.org/rfc/rfc2119
    title: "RFC 2119: Key words for use in RFCs to Indicate Requirement Levels"
  - id: rfc8174
    resource: https://www.rfc-editor.org/rfc/rfc8174
    title: "RFC 8174: Ambiguity of Uppercase vs Lowercase in RFC 2119 Key Words"
x-unfold-trial-role: lookalike
x-unfold-lookalike-of: deciding-what-to-build/one-clear-sentence.md
---

## What it says

RFC 2119 defines requirement levels for specifications:[^rfc2119]

- **MUST** (also REQUIRED, SHALL): an absolute requirement. **MUST NOT** (SHALL NOT): an absolute prohibition.
- **SHOULD** (RECOMMENDED): there may be valid reasons to ignore it, but the full implications must be understood and weighed first. **SHOULD NOT** (NOT RECOMMENDED) is the reverse.
- **MAY** (OPTIONAL): truly optional. An implementation without the option must still work with one that has it.

## Using them

Use the keywords only where they are actually required for interoperation or to limit harmful behaviour.[^rfc2119] They have these meanings only when written in capitals.[^rfc8174]

[^rfc2119]: RFC 2119: Key words for use in RFCs to Indicate Requirement Levels
[^rfc8174]: RFC 8174: Ambiguity of Uppercase vs Lowercase in RFC 2119 Key Words
