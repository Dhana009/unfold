# One job and boundaries

Cutting code by job behind small doors, so parts change alone.

## Idea

* [Hand dependencies in](dependency-injection.md) - Use when a function or handler needs a database, an email sender or another outside part. Pass what it needs in (dependency injection) instead of letting it import or create it; one bootstrap place picks the real parts, and tests pass fakes.
* [High cohesion](high-cohesion.md) - Use when deciding what belongs inside one module. Cohesion is the strength of association of the elements within a module; keep it high, so everything inside a unit belongs together and nothing unrelated sits with it.
* [Low coupling](low-coupling.md) - Use when deciding how parts of a system depend on each other. Coupling is how much one part breaks when another changes; keep it low: few, listed dependencies, used only through each part's front door.
