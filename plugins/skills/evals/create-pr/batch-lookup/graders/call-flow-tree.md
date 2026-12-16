---
type: regex
target: {source: file, path: pr.md}
pattern: '```diff\n(?:(?!```)[^\n]*\n)*?\+[^\n]*\n(?:(?!```)[^\n]*\n)*?```'
---
The description holds a diff code fence with at least one line marked +:
the diff-marked call-flow tree a non-trivial change carries.
