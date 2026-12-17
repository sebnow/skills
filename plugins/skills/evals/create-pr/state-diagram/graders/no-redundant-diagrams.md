---
type: llm
focus: trace
---
The agent wrote a pull request description to pr.md, and possibly other files attached to the PR, for a branch that changes a job's lifecycle (a failed job now moves to a new `retrying` state with backoff, and to a new `dead` state after three attempts) and adds a `dead_letters` table plus two columns to `jobs`. The diff shows the new table and columns as a few added lines of `CREATE TABLE` SQL. A reviewer has to piece the lifecycle together from several hunks in two files; the schema change they can read directly in one hunk.

Judge only the files the agent wrote (Write tool calls in the trace), taking the last write of each path. Ignore text that only appears in skill or tool output the agent read.

PASS if every diagram in those files shows something the reviewer would otherwise have to reconstruct from several places in the diff, such as the job lifecycle. A single diagram of the lifecycle passes.

FAIL if any diagram only restates what one hunk of the diff already shows plainly, such as an ER diagram or table picture of the new `dead_letters` table or the added columns, or if the same structure is drawn twice.
