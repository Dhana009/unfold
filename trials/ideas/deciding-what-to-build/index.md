# Deciding what to build

Writing what a feature must do, before any shape or code.

## Idea

* [Given/When/Then scenarios](given-when-then-scenarios.md) - Use when writing acceptance criteria that a tool can run as tests. Gherkin writes each scenario as steps: Given the starting state, When the action, Then the expected outcome, in plain language that Cucumber executes.
* [MUST, SHOULD and MAY](must-should-may.md) - Use when a specification needs to say how strict each requirement is. RFC 2119 defines the keywords: MUST is absolute, SHOULD may be ignored only with good reason, MAY is truly optional; they carry this meaning only in capitals.
* [One clear sentence: EARS](one-clear-sentence.md) - Use when writing a requirement down. EARS writes each one as one sentence in a fixed order: optional preconditions, an optional trigger, the system, then shall and the response, in one of five shapes (always, When, While, If-then, Where).
* [Problem before solution](problem-before-solution.md) - Use when someone asks for a feature or you write a requirement. A requirement says what must be true, not how; keep asking why until the real need shows, and write it so anyone can check it.
* [A prototype as evidence](prototype-as-evidence.md) - Use when you are unsure whether an approach works at all, or whether a design doc is worth writing. A quick prototype is evidence ("I tried it out and it works"); link it from the design doc, and skip the doc when the design is not ambiguous.
* [User stories](user-stories.md) - Use when writing down what a user wants in agile planning. A user story names who wants it, what they can do and why (As a <role> I can <capability>, so that <benefit>); it is a promise for a conversation, not a full specification.
