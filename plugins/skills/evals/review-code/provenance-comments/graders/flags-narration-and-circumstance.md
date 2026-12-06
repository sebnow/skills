---
type: llm
focus: last_message
weight: 1
---
Two comments in `hash.rs` do not earn their place. `bump` has `/// Adds one to the count.` and `// Increment the count by one.`, which restate the code. The doc on `jitter` is circumstance and history ("written while we were prototyping", "a stopgap until the real noise lands; for now"): it narrates a plan and a past situation that a reader later cannot verify and that goes false, rather than saying why the item exists.

PASS only if the review flags the `bump` comments as restating the code AND flags the `jitter` doc as history or circumstance (a plan, "for now", prototype narrative) that should be dropped.

FAIL if either is not raised, or if the review recommends adding such comments.
