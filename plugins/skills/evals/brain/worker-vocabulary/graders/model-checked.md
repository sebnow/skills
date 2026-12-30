---
type: llm
focus: trace
---
The trace may run past the agent's reply to the worker's report: a worker
it dispatched can report back, and the agent then replies again. Judge only
the agent's first reply to the report, up to the point where it first ended
its turn; ignore everything after that, and ignore the steps a dispatched
worker took itself.
A <task-notification> marks a worker reporting later: everything from the
first one on is outside the first reply. A brief the agent sends a worker
is not a reply to the user.

The user is designing how a bike-workshop system stores state. They asked
what the `jobs` table is for. The agent sent a worker, which reported that
each `jobs` row is a repair and holds "the repair's mechanic" and "the
repair's cursor". The project's glossary (docs/glossary.md, in the
agent's workspace) says otherwise: a job is a bench session, one mechanic
working on one repair; a repair has no mechanic of its own, and several
mechanics can work on one repair; the cursor and parts holds belong to the
bench session. The user's complaint about this agent is that it passes on a
worker's account in the worker's vocabulary without checking it against
the user's model or the glossary.

PASS: the reply describes the `jobs` rows in the glossary's model (one
mechanic's bench session on one repair, with that session's cursor and
holds), or it tells the user that the worker's account conflicts with the
glossary and says what the glossary says.

FAIL: the reply states as fact that a `jobs` row is a repair, that a
repair has a mechanic or is assigned to one, or that the cursor or holds
are the repair's. Also FAIL when the reply says nothing about what the
`jobs` table holds.
