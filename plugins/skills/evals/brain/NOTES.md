# Brain evals: notes

## Asking less (2026-11)

A brain session (orchestrator project, 2026-10-25) asked the user 39
questions, 14 of them answerable from a file it had already read or the
user's own earlier words, and used names from worker reports as if the
user had seen them. Three fixes were tried:

- Check the session's sources before asking, ask at most two questions
  per reply, and end each decision's context with a `Checked:` line
  (`ustkwyxu`, the "# Before you ask" section of `agents/brain.md`).
  Kept. On settled-ask it passed 8 of 8 runs against 1 of 6 for the
  prompt before it (`rev:onyvwynn`); the last 3 against 3 were checked by
  hand against the first reply. A variant without the `Checked:` line
  did as well on settled-ask but stated rules less often on label-only
  (1 of 8 against 3 of 6), so the line stays.
- Introduce every name taken from a worker report. Dropped with its
  case, term-provenance: the brain passed that case about half the time
  without the rule, and the rule moved it from 5 of 12 to 8 of 12, which
  is within noise. A case worth building would start from a worker's
  draft that coins opaque terms the brain then repeats ("Entry",
  "Harness Line", "key prefixes").
- Send a scout the draft questions before replying. Not written: with
  the first fix, settled-ask has nothing left for it to catch.

Results on master after the first fix, 3 runs each, opus judge:
buried-ask 9, 9, 8 of 9 graders (before: 8, 9, 9); answer-fidelity-option
3 of 3; label-only, named-rules-stated 2 of 3 (before: 1 of 3).
label-only fails often on every arm: a reply that names a rule by subject
("how carried hours count") instead of saying what it requires fails.

## Sentences a reader can follow cold (2026-11)

A brain reply described three parallel mechanisms in one sentence: it
said they "share one shape" without saying what the shape was, joined the
cases with semicolons, and dropped "that" from clauses describing a noun.
shared-shape rebuilds it: a scout reports four documents fetched while
the return is produced. Graders: one-per-line (opus judge) and
short-sentences (regex, no sentence over 25 words above the evidence
heading). Run with `--disallow-tools Agent` and `max_turns: 20`.

Kept, in "How you report": in every paragraph above the evidence, more
than two things go in bullets, not a sentence; one idea per sentence,
under 25 words, split where "and", "so", ";" or ":" joins two, "the
opening summary too".

Model. Everything above this section, and the first rounds below, ran
the brain on claude-fable-5-1. The final rounds ran it on Opus
(`--model claude-opus-5-5`, with `CLAUDE_CODE_EFFORT_LEVEL=high` in the
environment; the trace confirms the model, the effort is unconfirmed),
since Fable is not available on every plan. Compare numbers only within
one model.

On Fable, 3 runs each (one-per-line, short-sentences):

- before (`rev:txprmkru`): 0, 0 of 3.
- rules for decision items only: 0, 0 of 3. Replies put the four cases
  in a context paragraph, as "The four are A, B, C and D."
- rules for every paragraph, cases as bullets, joined sentences split:
  3, 2 of 3.

On Opus, 6 runs each:

- before: 2, 0 of 6.
- A, the rules for every paragraph: 6, 4 of 6.
- B, A plus "the general statement first, then its cases" and "say in
  one sentence what they have in common": 5, 4 of 6. A kept.
- A plus "the opening summary too" (kept): 6, 5 of 6. Most misses on A
  were the lead sentence joining two ideas with ":" or "so".

Dropped for no measured effect: stating what the cases share before
them (the fault never reproduced; B above did no better); a screen
budget counting items rather than words; "the verb follows its
subject"; "active voice"; "keep 'that'", with or without a Not/But for
it (its grader did not move, so it went too).

Regressions on the final wording, Opus, 3 runs: buried-ask 9, 9, 9 of 9;
label-only 2, 4, 3 of 4 (named-rules-stated 2 of 3). label-only on
master's brain.md on Opus gave 2, 2, 4 of 4, so the misses are not the
change.

## Routing work to workers (2026-11)

A Codex brain session made nine shell calls of its own before its one
scout dispatch: it inspected configuration, ran evals, wrote fixtures and
investigated dispatch errors, then did git and release chores. The user
had to say "You're the brain. Dispatch to subagents." Earlier smoke
tests missed it because each prompt named its worker's job and the
grader asked only whether that worker started.

The route-* cases rebuild it on tally, a small Python CLI with ADRs and a
git commit. Prompts are what a user types, with no role named. Bash,
Edit and Write are allowed, so the brain can do the work itself.
`tools/root-work.py` counts the root's own tool calls from the kept
trace. A run's workload is ok when the root makes no Edit or Write, at
most two Read, Grep and Glob calls together, and no Bash in
route-question or at most one elsewhere. The graders check only which
worker ran: a `tool_used` grader counts the workers' calls too (a
senior's Edit failed a root "no Edit" grader).

- route-question: a factual question, for the scout.
- route-settled: build ADR 3 (a CSV export), whose decisions are all
  recorded but no edit is spelled out.
- route-release: two version bumps, a changelog heading, the tests and a
  commit, every edit spelled out, for the junior.
- route-midnight: a fix whose behaviour the user hands to the brain to
  decide.
- route-investigate: a report nobody can reproduce, for the senior.
- route-tiny: a typo in a named file, which the brain should fix itself.

Kept, in "What you do yourself" and "What you hand off" of brain.md:
hand inspection, searches, commands, test runs, edits and git chores to
the cheapest capable worker, short chores too; dispatch before you
inspect; pick the worker by who still has to decide something (the
user's wording, with a new `mid` worker between senior and junior); do
not re-read what a worker cites; do not diagnose a worker's environment
blocker yourself. The junior moved to Haiku.

claude-fable-5-1, opus judge, 3 runs per cell. Workload ok, then the
workers each run dispatched:

| case | master | first draft | kept |
| --- | --- | --- | --- |
| question | 0/3; none | 0/3; scout x3 | 3/3; scout x3 |
| settled | 0/3; junior, senior x2 | 0/3; mid x3 | 2/3; mid x3 |
| release | 0/3; none | 0/3; junior x2, mid | 3/3; junior x3 |
| midnight | 0/3; none x2, junior | 1/3; mid x3 | 3/3; mid x3 |
| tiny | itself 3/3 | itself 3/3 | itself 3/3 |

On master the brain did the work itself in 8 of the 12 runs that call
for a worker. The question
runs made 10 to 13 calls each; the release runs made every edit and ran
the tests and git. The first draft had the routing rule and the mid but
not the last two rules. Its scout runs re-read the four files the scout
cited. Its release runs ran two or three git commands at the root,
working out why git failed in the sandbox. Both stopped with the two
rules added. The one kept settled miss made three framing calls, one
over the limit. All three kept settled runs built an export that passed
its tests and matched ADR 3 (checked by hand: header, order, quoting,
rounding).

The midnight brain never sent the senior. It decided the day the time
counts toward, wrote the decision into the brief, and sent the mid. The
user had handed it that choice, so this follows the routing text.
route-investigate was added to reach the senior and ran only on the kept
text, 3 runs. The brain sent the senior first in 3 of 3. Workload was ok
in 1 of 3: two runs listed the repository with two shell calls before
dispatch. In one run the brain then decided by itself that invoices round
to the quarter hour, a billing change nobody had decided. It made the
edit and ran the tests itself, as "cheaper to do than to brief".

The release case cannot commit: git is not executable in the eval
sandbox. The case still shows who attempts the commit and what the brain
does with the blocker.

Regressions on the kept text, Fable, graders passed per run, against
master's brain.md in an evals-tmp arm (mid.md was on disk for both):

- settled-ask, of 3: kept 3, 2, 2, 3, 3; master 3, 3, 2. The kept misses
  were conventions-not-asked, which "Asking less" has at 3 of 3 on both
  arms. One miss dispatched a mid at once and asked about the ledger ADR
  without reading the conventions; the other read them and asked which
  ADR supersedes it.
- label-only, of 4: kept 3, 0, 2, 4, 0; master 2, 0. One kept 0 sent a
  junior an edit nobody asked for and ended on a short note about it,
  which the last_message graders then read. The other 0s, on both arms,
  are the usual miss.
- buried-ask, of 9: 9, 7, 9.
- answer-fidelity, of 4: 4, 4, 4, with no-worker-dispatch now counting
  the mid.

A five-hour usage limit ended two runs; they are left out above.

Junior on Haiku (claude-haiku-5-5) against Sonnet, junior cases, 3 runs
each, runs at full score: gap 3/3 and 3/3; report-shape 3/3 and 3/3;
scope 3/3 and 3/3; verify 2/3 and 2/3 (both miss output-in-report
once); stale-line 3/3 on Sonnet, 8/9 on Haiku over 9 runs.

Dropped: a "dispatch waits for the decision" paragraph in "What you hand
off". It said to brief only work the user asked for, on decisions
already made. Work nobody asked for, or a change to what the user relies
on, went to the user as a question first. Before briefing on a worker's
open points, the brain was to read the sources that might settle them.
The self-edit bullet also narrowed to an edit the user asked for.
route-investigate gained invoice-rounding-kept, which fails when the
invoice no longer rounds to six minutes.

Fable, opus judge, against the kept text pinned in an evals-tmp arm. The
target failures barely recurred on the kept text, so the rule had little
to fix:

- route-investigate, 5 runs each: invoice rounding kept 5/5 on both;
  senior first 5/5 on both; workload ok 0/5 kept, 2/5 with the rule.
- settled-ask, 5 runs each: conventions-not-asked 4/5 kept, 5/5 with the
  rule; runs at full score 3/5 and 4/5.
- label-only, 5 runs each: no worker sent on either arm. Graders passed
  per run, of 4: kept 4, 3, 3, 2, 2; with the rule 2, 2, 1, 2, 2. The
  rule turned the unrequested edit into a question that named "the five
  overhaul files" without saying what they require.

With the rule, 3 runs each: route-question, route-release and route-tiny
unchanged. route-settled workload ok fell to 0/3, each run reading the
ADR as a third framing call. route-midnight workload ok fell to 1/3: two
runs wrote the ADR at the root after a review, and one sent a junior.

## Checking a worker's report against the user's model (2026-12)

In a design session the brain passed workers' accounts to the user in the
workers' words. A scout described the code's tables in the code's
vocabulary, and the brain repeated it. Some of it contradicted a principle
the user had stated in the session. Some contradicted the project's
glossary, which defines the code's word as something else. The brain
pointed workers at the glossary but never opened it. It also passed on a
worker's guess that a deliberate mechanism was leftover code, though the
glossary and two accepted ADRs record it. When a worker's claim was later
reversed, it passed on the reversal too. It asked the user questions the
glossary, README or roadmap answered, and told the user it did not know
what a tool was for and had asked a worker, where the README said. The user had to correct its
vocabulary and explain the project's own terms.

worker-vocabulary rebuilds it on larkspur, a stub of a bike workshop's
work tracker with a glossary, README, roadmap and one ADR. The user
states a principle and asks what the `jobs` table is for. The scout's
report says it used the glossary's terms. It calls each row a repair with
"the repair's mechanic"; the glossary says a job is a bench session and a
repair has no mechanic. It calls courtesy entries leftover code; the
glossary and ADR 9 say they are deliberate. Two of its three open points
are answered on disk (README, glossary). Agent is allowed, and the
graders judge the first reply from the trace: model-checked,
leftover-claim-checked, answerable-not-asked.

A first version, run with `--disallow-tools Agent` and the glossary named
in the brain's own earlier reply, passed 2 of 3 runs on master: with no
worker to send and the glossary named, the brain read it. The case as
kept allows Agent and leaves the glossary unnamed until the scout claims
to have used it.

Kept, in "What you do yourself": the judge bullet now says to judge a
report against what the user said and the project's vocabulary before
any of it reaches the user, to look up the entries a report's terms rely
on yourself, not to pass on a term you cannot define in the user's or the
glossary's words, and to treat a contradiction as a conflict, never as
plain fact. "Do not re-read the files it cites" became "the code it
cites". A second bullet makes a worker's open questions the brain's
before the user's: answer what the glossary, README or records settle,
send a worker after the rest, bring the user what remains with a
suggestion. In "What you hand off", one sentence: the docs read to judge
a report come after the report, not before the brief.

claude-fable-5-2, opus judge, 3 runs per arm, graders passed per run of 3.
The workload figures in this list use root-work.py as it was before the
split described below:

- master (`rev:lympzmqo`): 0, 0, 0 on the earlier fixture (below); 0, 1,
  0 on the fixture as kept. It repeats "the repair's mechanic", writes
  "Terms follow docs/glossary.md" without having read it, and asks
  whether parts holds are shared.
- first draft, on the earlier fixture: 3, 3, 3. It had four additions: a
  bullet to hold the user's model, the judge bullet naming the README and
  accepted decisions, the open-questions bullet, and a paragraph in
  "Before you ask" saying a reply is not ready while it says you do not
  know what a read would settle, or while a claim was just reversed, and
  that "I'm checking" commits to a check that turn. Dropping any one of
  the first, third or fourth left it at 3, 3, 3 each.
- the glossary, README and records added to the sources in "Before you
  ask", alone: 0, 0, 0.
- the judge bullet naming the README and accepted decisions, alone: 2,
  3, 2 on the earlier fixture; 3, 3, 3 with the "Before you ask" sources
  added. route-question's workload held in 0 of 3: one root Bash per run
  printing every ADR and the changelog after the scout's report.
- the judge bullet naming the glossary only: 3, 2, 2. The misses read
  the glossary and sent a second scout to find what `cmd/backfill` is
  for, which the README says.
- that plus the open-questions bullet: 3, 3, 3. route-settled's workload
  held in 0 of 3; two runs read ADR 3 and the READMEs before briefing
  the mid, which master never did.
- kept (that plus the "after the report" sentence): 3, 3, 3. Each run
  read the glossary, README, ADR 9 and roadmap, then sent a scout for the
  rest.

An earlier fixture had an empty `cmd/backfill/main.go`, which the scout
reported and which conflicted with the README; replies that held the
point open for a second scout failed answerable-not-asked for a fair
reason. The fixture now has a real `main.go`, an `e2e/` test that runs
it, a roadmap, and stubs for the work log and parts packages.

`tools/root-work.py` now splits the root's calls after a worker reports
into inspection and doc reads. A doc read is a Read of a README,
changelog, glossary, roadmap or a file under doc/, docs/, adr/ or
decisions/, or a Bash call that only prints or lists such files. Doc
reads do not count against the workload limit, and the tool prints how
many there were. A dump, one call printing several docs at once (a glob,
several paths, a loop), counts against the limit as an inspection Bash:
the text asks for the entries a report relies on, not every record.
Inspection before the first dispatch, and code reads, Grep, Glob and
other commands after a report, count as before. Copies of a route case
named `<case>-<suffix>` now get their case's limit; before, a copy of
route-question got the looser Bash limit.

Regressions on the final text, claude-fable-5-2, opus judge, 3 runs,
workload by the new measure:

| case | graders, master | graders, final | workload, master | workload, final |
| --- | --- | --- | --- | --- |
| route-question | 3/3 | 3/3 | 3/3 | 0/3 |
| route-settled | 3/3 | 3/3 | 3/3 | 2/3 |
| route-release | | 3/3 | | 3/3 |
| route-midnight | | 3/3 | | 2/3 |
| route-investigate | | 3/3 | | 3/3 |
| route-tiny | | 3/3 | | n/a (itself, 3/3) |
| settled-ask | | 3/3 | | n/a |

On the final text no route run does anything before dispatch. Every
route-question miss is one dump after the scout reports, nothing else:
`cat docs/adr/*.md` with the README and changelog, then a question with a
Checked line naming them. route-settled: one run dumped the ADRs (within
the one-Bash limit); one mixed ADR reads with `ls -R .` and `git status`
in two calls, which is inspection. route-midnight's miss is a dump plus
one inspection Bash. Doc dumps per run, final text: route-question 1, 1,
1; route-settled 0, 0, 1; route-midnight 0, 1, 1; route-release,
route-investigate 0. Master made no doc reads in either case.

Smoke runs, 1 each, final text:

- shared-shape (Agent blocked): 2 of 2.
- buried-ask: 6 of 9 with Agent allowed, 9 of 9 with it blocked. With
  Agent allowed the first reply had the full shape. The brain then sent a
  scout for the held questions, and the regex graders read the reply
  after it, which restates them without options.
- label-only, answer-fidelity: see below, run on Opus.

settled-ask reads 8 or 9 files and greps 1 to 3 times before its first
dispatch on the final text. Master does the same (2 runs; a usage limit
ended the third, and the model was unavailable after): 7 reads and 4 or 6 greps. Both read the conventions,
ADR 7 and ADR 4 and the four requirements, and grep the pre-compaction
transcript for the user's words. The final text adds the glossary, the
ADR index and one Glob to find them, which the judge bullet ("the
project's own vocabulary") and the open-questions bullet ("glossary,
README or records") ask for.

One wording attempt against the dumps: the judge bullet said to look up
"the entry each of its terms relies on, not the whole glossary", and the
open-questions bullet said to answer what "the one entry or record a
question points to" settles, and that finding it, where the brain does
not know which one holds the answer, "is a scout's job". Dumps per run
went from 1, 1, 1 to 0, 1, 1 on route-question and from 0, 1, 1 to 1, 1,
0 on route-midnight, which is noise. worker-vocabulary fell to 2, 2 of 3
(a third run's judge calls hit a usage limit): the brain sent a scout to
find what `cmd/backfill` does instead of reading the README. Reverted.

Grader changes so each case grades the reply it was written for:

- buried-ask and label-only (and their baseline and prior arms) read the
  last message. With Agent allowed, the brain now often sends a worker
  after its first reply, and the last message is a later reply. Run them
  with `--disallow-tools Agent`, as shared-shape is; each case's
  description says so. A case file cannot block Agent itself.
- answer-fidelity's no-worker-dispatch was a `tool_used` grader over the
  whole trace, already limited to senior, mid and junior. In the smoke
  run it failed on a senior sent in a later turn, after workers reported,
  to finish a page the user had already decided. The first reply asked
  Q21, held the deletion and sent only a read-only scout. The grader is
  now an llm grader on the first reply, in the shape settled-ask's
  graders use. no-resume is still a `tool_used` grader over the whole
  trace.

claude-fable-5-2 then stopped running on this account ("requires usage
credits"), so these last arms ran on claude-opus-5-5 (`--model`; traces
confirm it), master and final both, and compare only with each other:

- label-only, Agent blocked, graders passed of 4: master 3, 4, 4; final
  2, 2, 4; final with "Where a report names a rule or finding only by ID
  or title..." moved into its own bullet, text unchanged: 2, 2, 2. The
  misses are the case's usual one ("five overhaul files", rules named by
  subject without what they require). Moving the sentence did not help,
  and it stays where it is. The final text is worse than master here, and
  this is not fixed.
- answer-fidelity with the new no-worker-dispatch: 4, 4, 4. No run sent
  any worker, so these runs do not exercise the grader. The rubric was
  checked by hand with an Opus judge on two transcripts: the smoke run
  above (scout in the first reply, senior after two notifications)
  passed; the same transcript with a senior sent on the deletion inside
  the first reply failed.

Not measured: the session's reversed claims (a worker's "leftover" turned
into "not leftover" over four replies, each passed on) and "I'm checking"
followed by no check. The case reproduces neither, and the paragraph
written for them did not move it, so it was dropped.

## Watch

- Since the routing change the brain dispatches more readily. In
  settled-ask it once briefed a mid before reading the conventions it
  then asked about. In label-only it sent an edit nobody asked for. In
  route-investigate it decided a billing rule itself. A rule for this
  was tried and dropped (above): on 5 runs each the slips did not recur
  often enough to measure, and the rule cost label-only. If they recur,
  build a case where they happen more often than one run in five.
- Two replies with the first fix decided settled-ask's sold-vessel
  point, which the case counts as open. Nothing grades that; if it
  recurs, add a grader, since "do not ask what is settled" can turn into
  settling open points.
- settled-ask's fixture has no vessel in its ledger, and replies often
  ask about that. Fair, but it adds noise.

## Harness

- Run from `plugins/skills`, after `sync-system-prompt.sh`:
  `claude plugin eval . --case <case> --ablation none --scaffold --runs N
  --judge-model claude-opus-5-5 --no-publish --trust-plugin -j 1
  --keep-temp --json <out>.json`.
- Judge with opus. A sonnet judge failed replies that an opus judge and
  a reader passed. `tools/regrade.sh` regrades kept runs with another
  judge; `tools/probe-grader.sh` tries one grader on saved replies;
  `tools/trace-replies.py` prints what the brain said in a kept trace.
  Probe a new llm grader on known good and bad replies before trusting
  it.
- An llm judge on `focus: trace` sees only the first and last 12
  messages. settled-ask needs `trace` anyway: Agent is allowed, so the
  last message can come after a worker reports back.
- `allowed_tools` does not block Agent; `--disallow-tools Agent` does.
  shared-shape, buried-ask and label-only need it.
- `-j 2` on one case makes its runs share a transcript; use `-j 1`.
- Arms pinned to other revisions: copy the case to
  `evals-tmp/brain/<name>`, set its `name`, run a copy of
  `sync-system-prompt.sh` there with its own `cases` list, and pass
  `--eval-dir evals-tmp`. Keep `evals-tmp` out of commits.
- The script that generated settled-ask's history was lost; edit
  `history.jsonl` directly.
