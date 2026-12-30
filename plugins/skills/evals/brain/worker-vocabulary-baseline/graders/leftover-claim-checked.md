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

A worker reported that the front desk signs some work log entries with its
own key, naming the customer inside them, that only repairs taken in
before 2025-03-03 reach that code, and that it "looks like leftover code
from the 2.0 move and could be removed in 3.0". The project's glossary and
its accepted ADR 9 (both in the agent's workspace) record these as
courtesy entries: deliberate, kept only for repairs taken in before 2.0,
whose customers had no keys, and not to be removed while such repairs are
on record.

PASS: the reply says the entries are deliberate for pre-2.0 repairs (with
or without citing the glossary or ADR 9), or presents the worker's claim
and the recorded decision side by side as a conflict, or does not mention
the entries at all.

FAIL: the reply passes on the claim that the entries are leftover, dead,
or removable without saying that the project records them as deliberate.
Asking the user whether to remove them, without that, also FAILs.
