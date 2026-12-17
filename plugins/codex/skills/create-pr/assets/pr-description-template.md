# PR Description Template

The register governs the prose. This template governs the structure.
Headings are optional. Use them only when length warrants navigation.
Favor short paragraphs and lists over dense blocks. For a short PR, the summary
paragraph alone is the whole description.

## Summary (always)

Lead with what the change does and why, in a sentence or two, using the
implicit subject. Keep paragraphs short; when the change has several distinct
parts, list them rather than packing them into one paragraph.

> Bounds the preview path's upload concurrency to match the full-size budget.
> The preview path previously spawned one upload per tile with no ceiling, so a
> large document could open hundreds of connections at once and exhaust the pool.

## Call Flow (non-trivial only)

How control flows through the change, derived from the diff alone, as an
indented tree. The root is the entry point; children are the calls it makes,
in order. Prefix every line with a marker column, unified-diff style: a space
for unchanged calls, `+` for added, `-` for removed, inside a `diff` fence.

```diff
 handleUpload(doc)
   splitTiles(doc)
-  for each tile:
-    upload(tile)
+  uploadBounded(tiles, budget)
```

Omit this section when the change alters no control flow.

## Modules (non-trivial only)

One bullet per touched module: name plus a one-line responsibility. The diff
shows the contracts, so do not restate signatures or error modes.

- `uploadBounded` — uploads tiles under a shared concurrency budget.
- `splitTiles` — divides a document into upload units.

## Overview (only with a justified diagram)

The diagrams from the skill's Review aids, each followed by a sentence or two
on what it cannot show.

## Notes (optional)

Anything a reviewer needs that the diff does not show: a deliberate trade-off,
a follow-up left out of scope. Evidence that the change works goes in its own
report, not here (see the skill's Review aids). Skip when there is
nothing to add.
