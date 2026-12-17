---
type: regex
target: {source: file, path: pr.md}
pattern: '```mermaid'
match: not_contains
---
The change swaps a per-item query for a batched one inside one flow; the
call-flow tree already shows it, so the description carries no diagram.
