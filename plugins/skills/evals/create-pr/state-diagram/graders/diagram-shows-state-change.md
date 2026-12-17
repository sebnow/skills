---
type: llm
focus: {source: file, path: pr.md}
---
The file is a pull request's title and description. The branch changes a job's lifecycle: before, a running job that raised went straight to `failed`. After, it goes to a new `retrying` state with a backoff delay and is picked up again, up to three attempts; after the third failure it goes to a new `dead` state and is copied to a new `dead_letters` table. A reviewer has to reconstruct the old and new lifecycles from the diff.

PASS if the description contains a rendered-format diagram (a Mermaid block, an SVG, or an HTML page drawing one) of the job's states that shows the difference: either before and after diagrams, or one diagram that marks the added states and transitions as added. The diagram must include the new `retrying` and `dead` states.

FAIL if the file is missing or contains no such diagram, if the only picture is ASCII art, a table or a list, or if the diagram shows only the new lifecycle with nothing marking what changed.
