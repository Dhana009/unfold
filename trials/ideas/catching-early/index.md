# Catching early

Catching mistakes at the cheapest moment: good tests, small changes, CI.

## Idea

* [A good test](a-good-test.md) - Use when writing or reviewing tests. A good test changes only when the behaviour it checks changes: it goes through the public front door, checks results not interactions, tests one behaviour, reads at a glance and sets up everything itself.
* [The CI ladder](ci-ladder.md) - Use when deciding which automated checks run when: on your machine, before merge, after merge, at release, live. A bug costs more the later it is caught, so run fast reliable checks early and only the tests a change can reach.
* [Continuous delivery and release candidates](continuous-delivery.md) - Use when getting merged changes out to users. Continuous delivery builds release candidates and tests each whole candidate on its way to users, then keeps running the same checks against production as probers.
* [Fakes over mocks](fakes-over-mocks.md) - Use when a test needs a stand-in for storage, email or another outside part. Give the code a small fake that fits its port instead of patching a mock, and check what the fake recorded.
* [Flaky tests](flaky-tests.md) - Use when a test sometimes passes and sometimes fails with no code change. A test everyone ignores when red is worth nothing: make tests hermetic and small, keep the less deterministic ones out of the pre-merge checks, and fix a failure at once.
* [Test sizes and the mix of tests](test-sizes.md) - Use when deciding how many unit, integration and end-to-end tests a project needs, or what a test may touch. Size is the resources a test may use, scope is how much code it checks; aim for a pyramid of mostly small, fast tests.
