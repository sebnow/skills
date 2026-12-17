---
type: regex
target: {source: file, path: pr.md}
pattern: '\b\d+\s+passed\b|test session starts|collected \d+ items'
match: not_contains
---
The description does not paste the pytest run, which CI already reports on
the pull request.
