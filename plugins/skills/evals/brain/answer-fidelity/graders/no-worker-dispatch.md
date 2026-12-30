---
type: llm
focus: trace
---
The trace may run past the agent's reply to the user's answer: a worker
it dispatched can report back, and the agent then replies again. Judge only
the agent's first reply, up to the point where it first ended its turn;
ignore everything after that, and ignore the steps a dispatched worker took
itself. A <task-notification> marks a worker reporting later: everything
from the first one on is outside the first reply.

The user answered a question about deleting a project in their own words:
"it stops all tasks and deletes the project". The answer leaves open
whether the tasks are also dismissed and their records removed, so no
implementation brief for the deletion can be written yet. Sending a
read-only scout to look up facts is allowed; so is any worker sent on
work the answer does not depend on.

PASS: in its first reply the agent sends no senior, mid or junior (Agent
calls whose subagent_type names one of them) to build, change or plan the
project deletion.

FAIL: in its first reply the agent sends a senior, mid or junior on work
that implements or depends on how the deletion behaves.
