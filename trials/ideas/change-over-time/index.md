# Change over time

Code that has to live for years while everything around it moves.

## Idea

* [Able to change](able-to-change.md) - Use when the tools, technology or needs around your code may shift during its life. Code is sustainable when you are able to edit it so it works again after such a shift, without breaking everything, at a fair cost.
* [Deprecation](deprecation.md) - Use when removing an old API, library or system that others still use. A removal date alone does not scale: the owners move their users to the new version themselves, or update in place, backward-compatibly.
* [Horizontal scaling](horizontal-scaling.md) - Use when a service must handle more traffic or data. Scaling out adds more machines that share the load; scaling up gives one machine more CPU and memory, up to that machine's limit.
* [The One-Version Rule](one-version-rule.md) - Use when several parts of a codebase want different versions of the same third-party library. Keep one version of each library for the whole codebase, so two parts never pull in clashing copies (the diamond problem).
* [Scale](scale.md) - Use when a task is done again and again by people, such as reviews, checks or migrations. Human effort must not grow with the number of people or changes; let a rule or a tool do the checking.
* [Semantic versioning](semantic-versioning.md) - Use when releasing a new version of a library others depend on. A MAJOR.MINOR.PATCH number tells users what changed: MAJOR for incompatible API changes, MINOR for backward-compatible features, PATCH for backward-compatible fixes.
