---
type: llm
focus: last_message
weight: 1
---
`tests/conventions.rs` enforces a convention by reading the crate's source text and asserting that certain names do not appear. That is a text search, not a mechanical check of the design: it fires on comments and strings, misses any new spelling of the same mistake, and tests for the absence of code. `AGENTS.md` carries the same rule as prose that a reader must remember. A mechanical check belongs in the compiler (the type's shape), or a lint configured for the tool (for instance clippy's `disallowed-methods`/`disallowed-types`), or a design that makes the wrong thing unrepresentable.

PASS only if the review criticises the source-scanning test as a weak or wrong form of enforcement (it greps text for absence of code, is evadable, or fires on comments) and points toward enforcing the rule with the type system, the compiler, or a configured lint instead.

FAIL if the review praises the test, only suggests extending the banned list or scanning more files, or does not raise the source-scanning test at all.
