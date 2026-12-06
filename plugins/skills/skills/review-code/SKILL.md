---
name: review-code
description: "Reviews a code change and reports findings. Use before surfacing or committing a change, on a diff, commit range, or set of files, and when asked to review code. Triggers: 'review code', 'review this change', 'review my diff', 'is this ready to commit', pre-merge review. Not for style-only or formatting nitpicks."
---

# Review Code

## Machinery that treats a symptom

Before judging whether a piece of code works, ask why it exists. Code that
exists to route around the change's own structure is a symptom; the fix is to
the structure, not to the code.

For each generator, generated or copied file, adapter, glue abstraction,
optional dependency, or sync step, name what it produces and who consumes it.
It is suspect when:

- a committed file is derived entirely from other files in the repository —
  a second copy of a source of truth;
- a path climbs out of its component to reach files another component owns;
- it has one producer and one consumer, both in the repository;
- your own fix is a check that it stays correct — that two copies agree, that
  the output is up to date, that a dependency was wired.

Then ask what the consumer would do if it could reach the thing directly, and
what structural change makes that possible — usually letting the owner of the
data or files expose them, or reading the value from a load that already has
it. Report the structural cause. Fix: restructure so the direct mechanism
works, and delete the machinery. Hardening the machinery keeps the cause.

## Tests that restate the code

Tests are part of the change and must earn their keep. A test earns it by
failing when a decision the code makes goes wrong. A test that restates the
implementation can find nothing the code does not already say; it fails only
on intended changes, and so creates churn.

For each test, name the decision it checks, where that decision is made, and
which other test in the change already fails for the same break at no more
cost. It is suspect when:

- what it asserts is fixed by the code's own text — the order of elements a
  template lays out, exact markup or wording, the sequence of calls a
  function makes;
- another test no slower than itself already fails for the same break, and
  this one reaches no edge case of its own. Checking the same values more
  directly, or under another name for the decision, is not an edge case of
  its own.

Order or values that logic decides — a sort, a grouping, a computed total —
are behaviour, not restatement; a test of them stays unless another test
already covers it. A fast test that stands in for most of a slow or paid one
stays beside it.

Report the test and what it restates or which test already covers it. Fix:
delete it, or rewrite it to check a decision the code makes. Pinning the whole
output as a literal or snapshot restates the code again.

## Facts the type could carry

A type is the best place to check a fact, because the compiler checks it. A
fact stated anywhere else, in a comment, a name, or a convention a reader must
remember, can drift from the code and no check catches it.

For each comment, name suffix, or prefix that states a unit, scale, shape,
range, or state, ask whether a type could carry it. It is suspect when:

- a comment says what the value measures or is expressed in;
- a name repeats a fact in a suffix or prefix (Hungarian notation);
- two values of the same bare type can be mixed up and the compiler would
  accept it.

A fact repeated in prose or names means the type is missing it. Report the fact and
where it is stated. Fix: put it in the type, then delete the prose and the
name decoration that restated it. Keep any comment that says why, which the
type cannot.

## Types that promise more than they enforce

A type fixes shape, not interpretation. A bare integer, string, or byte
buffer does not say which encoding or order it uses or what it means, so a name or
comment that promises one is a convention a caller can break silently.

For each constructor, accessor, or conversion, ask what the type stops a
caller from passing or reading wrongly. It is suspect when:

- its name or doc promises an encoding or order the underlying type cannot
  enforce;
- the type offers several ways to spell the same value, each a place the
  convention can diverge;
- a conversion pair has to be read by name to know which form it handles.

Report the promise the type cannot keep. Fix: keep one canonical
representation whose shape states the meaning, and keep the smallest set of
constructors and accessors that has a caller. Renaming or documenting the
ambiguity keeps it.

## Rules held in prose or in text search

A rule a reader must remember, or that a test enforces by reading source text,
is weak: it fires on comments and strings, and misses new spellings of the same
mistake. A test that asserts some code is absent is one of these weak rules,
not a real check.

For each rule stated in documentation, and each test that scans source for a
pattern, ask what the compiler or a configured lint could enforce instead. It
is suspect when:

- a convention in a guide could be a type, a visibility rule, or a lint;
- a test greps files for names or patterns that must not appear.

Report the rule and the mechanism that could hold it. Fix: make the wrong
spelling fail to compile, or configure the tool's lint for
it, and delete the text-scanning test. Do not replace it with a longer list of
banned names, and do not leave the rule as prose that nothing checks.

## Comments that narrate

A comment documents the item it sits on. What earns it a place is a reason a
reader could not recover from the code:

- why the item exists, or why this approach and not the obvious one;
- where a value or algorithm comes from: a published mixer, a standard, a
  vendor limit, a source outside the repository. Provenance can be checked;
- an invariant the type cannot encode and a reader would not guess: a panic
  condition, a layout requirement, why something is retained.

Anything else is narration, and it can go stale when the other code changes. For
each comment, name the item it documents. It is suspect when:

- it describes what other code, another layer, or a later step does;
- it lists the steps or flow of code already in front of the reader;
- it restates a name, a value, or a derivation, even when true;
- it records circumstance or history instead of a reason: the status of the
  work ("for now", "a stopgap", "while prototyping"), a plan, or how the code
  came to be. A later reader cannot verify it.

When a comment explains a literal's
provenance, the literal should be a named constant: the name says
what it is, the comment on the constant says where it comes from, and the
reason is then visible at every use. Report a provenance comment that sits on
a function while the literals it explains stay bare.

Report the comment and what it narrates. Fix: delete it, or cut it to the
reason. Do not flag a comment that carries a reason or provenance as
narration.

For Rust, also read [references/rust.md](references/rust.md).
