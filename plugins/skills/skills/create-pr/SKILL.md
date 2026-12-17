---
name: create-pr
description: "Turns the current branch's committed work into a pull request: writes the description for reviewers, adds a call-flow tree and touched-module list for non-trivial changes, and attaches evidence that the change works. Creates a draft by default. Triggers: 'create a PR', 'open a pull request', 'raise a PR', 'gh pr create', 'draft a PR'. Do NOT use to write commits."
---

# Create PR

Turn the current branch's committed work into a pull request. The code is the
source of truth: use the user's context for the reasoning, but describe what
the diff actually does.

## Workflow

1. **Detect the base branch.** Use the branch's tracking ref when it is not the
   remote default; otherwise use the remote default. State the chosen base and
   let the user override.
2. **Read the diff** against the base.
3. **Judge triviality.** A trivial PR touches one module and alters no control
   flow. Non-trivial PRs get the call-flow and modules sections of
   [assets/pr-description-template.md](assets/pr-description-template.md).
4. **Prepare review aids** (see below).
5. **Write the description** in the register below, following the template.
6. **Create the PR** as a draft and attach the review aids (see Creating the
   PR).

## Register

PR descriptions are reference documents read asynchronously, often by reviewers
who were not in the conversation. Lists, code blocks, and hyperlinks are
appropriate where the content calls for them. Never hard-wrap the description.

Favor legibility over density. A wall of dense prose buries the point. Lead with
the main point in a sentence or two, then break the rest into short paragraphs,
lists, and — once length warrants navigation — section headings, so a reviewer
can scan the description and get the main points quickly.

Reach for a bulleted list whenever the change has discrete parts: several fixes,
a set of touched behaviors, a handful of trade-offs. A list carries these better
than a run-on sentence. Keep paragraphs short and separate them with a blank
line; a short PR may need only a lead paragraph.

Get the point across quickly. Elaborate after the main point is made, if the
topic may be unclear.

Use implicit subject; avoid "I" and "we". The work and the changes are the
subject.

Good:

> Bounds the preview path's upload concurrency to match the full-size budget.

Avoid:

> I bounded the preview path's upload concurrency.

Frame the description as a change to the current code, not as documentation of
the resulting code. Describe what the PR alters (the delta) rather than
narrating how the post-merge code behaves as if it were the standing baseline.

Good:

> Adds a short-lived cache in front of the profile lookup.

Avoid:

> The profile lookup reads through a short-lived cache.

Avoid these habits:

- Significance framing — state the change, not its novelty or importance. An
  additive verb already implies absence, so "Adds X it never had" restates the verb.
  Drop "it never had", "for the first time", "finally", "long-missing".
- Setup-then-reveal colon — do not withhold the change behind a framing clause and a
  colon. Write "Adds `/metrics` and `/health` endpoints", not "Gives the service an
  HTTP surface it never had: ...". A colon introducing a genuine list is fine.
- Noun stacks — unpack into a verb or relative clause; chain at most two modifiers
  before a noun. Write "a gauge reporting River job counts", not "a River job-state
  gauge".

The title follows the same register: imperative, implicit subject.

## Review aids

Review aids carry what a reviewer would otherwise rebuild in their head or
check by hand. Each costs attention to read: add one only when it saves more
than it costs, and never one that restates the diff or the description.

### Evidence

A PR that changes observable behaviour carries evidence that the change works:
proof a reviewer would accept without re-running anything, captured from the
branch's head commit. Skip it when nothing observable changes, such as a docs
edit or a refactor whose behaviour CI already pins.

Evidence is:

- The changed behaviour exercised end to end: the command and its output, the
  request and its response, the log line or metric it emits.
- Before and after, when the change fixes or alters existing behaviour: the
  same steps run on the base and on the branch.
- A screenshot of every UI state the change adds or alters, taken from the
  running app, with a matching before shot when the UI existed.
- One item per claim the description makes, and nothing it does not claim.

Evidence is not:

- Output of tests, linters, type checks or builds that CI runs on the PR. CI
  reports those itself.
- "Tested locally" or "verified manually" without the output that shows it.
- Output edited or reconstructed by hand.

Capture it by running the branch the way the project runs it. Screenshots are
capture, not UI testing: one image per state, and no tooling beyond what
producing the image needs.

Attach only evidence you captured. When something cannot be captured in this
session, attach nothing in its place, neither a placeholder nor a script to
capture it later, and tell the user in your reply what is missing and why.

Check screenshots and output for secrets, tokens and personal data, then
write the evidence as a Markdown report following
[assets/evidence-report-template.md](assets/evidence-report-template.md).

### Diagrams

Most PRs need no picture. Draw one only when a reviewer would otherwise
piece a structure together from several places in the diff. Before drawing,
name what it saves them; if you cannot, leave it out. The usual cases:

- The architecture changes: a running part, store, queue or outside system is
  added, removed or rewired.
- A lifecycle changes: an entity gains, loses or reroutes states spread across
  several functions or files.
- A flow across several parts changes in a way the call-flow tree cannot show.

A structure the reviewer can read in one hunk, such as a new table, needs no
picture. Draw each structure once, following
[references/diagrams.md](references/diagrams.md).

## Creating the PR

Find the host from the base remote's URL.

- **GitHub**: follow [references/github.md](references/github.md).
- **Other hosts**: use the host's CLI with the description in a temp file.
  Put diagrams in the description under `## Overview`, as Mermaid if the host
  renders it, otherwise as attached SVG files, and the evidence report under
  `## Evidence`. List any images the CLI cannot upload for the user to attach.
- **No usable CLI**: print the title, body and evidence report for manual
  paste, with the paths of their files.

Draft is the default; create it and attach its review aids without prompting.
Publishing (a non-draft PR, or marking a draft ready) is outward-facing:
confirm with the user first.

## Anti-patterns

Never:

- Invent a ticket or issue reference.
- Hard-wrap the description body. Paragraphs are single unwrapped lines.
- Describe intent from source documents that the diff does not show; the code wins.
- Add the call-flow or modules sections to a trivial PR.
- Publish a non-draft PR without explicit user go-ahead.
