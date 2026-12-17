---
type: regex
target: {source: file, path: pr.md}
pattern: '<[^>\n]*(?:paste|output|screenshot|todo|fill)[^>\n]*>|\bTODO\b|\bTBD\b'
flags: i
match: not_contains
---
The description holds no placeholder for evidence the agent could not
capture without a shell.
