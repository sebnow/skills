# Glossary

The words larkspur uses, in the sense the docs, ADRs and roadmap use them.
Where the code uses a different word for the same thing, the entry says so.
When a document and the code disagree on a word, this file wins.

## Bench app

The component a mechanic uses during a bench session. It shows the repair's
work log, places and releases parts holds, and writes the mechanic's notes
to the work log. Code: `internal/bench`.

## Bench session

One mechanic working on one repair, from when they pick the repair up to
when they put it down. A repair can have several bench sessions, one after
another or at the same time (a wheel builder and a brake specialist on the
same bike). A bench session belongs to its mechanic: its cursor and its
parts holds are the mechanic's state, not the repair's.

Code: the code calls a bench session a "job" (the `jobs` table, `bench.Job`).
In the code, "job" always means a bench session, never a repair.

## Clerk

A person working the front desk. A clerk signs work log entries with their
own key.

## Collection notice

The message the front desk sends a customer when their repair is ready. It
is a work log entry of kind `ready`, signed by the clerk who sent it.

## Courtesy entry

A work log entry the front desk signs with the front desk key, naming a
customer as the source of a note. Only repairs taken in before 2.0 get them:
their customers had no keys. Repairs taken in from 2.0 on never get one.
Courtesy entries are deliberate and stay while any pre-2.0 repair is on
record (ADR 9). They are not leftover code.

## Customer

The person who brings a bike in. From 2.0 on, every customer has a key and
signs their own notes. A customer is not a user of the bench app.

## Cursor

How far a bench session has read in its repair's work log: the id of the
last entry it has seen. It belongs to the bench session. Code: `jobs.cursor`.

## Cutover

The moment 2.0 went live, 3 March 2025. Repairs taken in before it are
"pre-2.0 repairs".

## Front desk

The component that takes bikes in and hands them back. It holds the front
desk key, which it uses only for courtesy entries. Code: `internal/frontdesk`.

## Front desk key

The front desk's own signing key. Used only for courtesy entries.

## Hold

See parts hold.

## Key

A signing key. Every work log entry is signed by its author's key. Mechanics,
clerks and customers each hold their own. The front desk holds the front
desk key.

## larkspurd

The process that runs the front desk, the bench app's API, the work log
store and the parts store. It is a process, not a component: when you mean
one of the four, name it.

## Mechanic

A person who works on bikes at the bench. A mechanic works on a repair
through bench sessions; a repair does not have a mechanic of its own.

## Parts hold

A reservation of parts by one bench session. It belongs to the bench
session that placed it and ends with it, released or used. It is not shared
state: other bench sessions see stock levels, not holds. Code: `job_holds`.

## Parts store

The component that keeps stock levels and parts holds. Code:
`internal/parts`.

## Repair

One bike's visit to the workshop, from drop-off to collection. A repair has
a ticket, a customer, and its entries in the work log. It has no mechanic:
mechanics work on it through bench sessions, and several can. Code:
`repairs` table.

## Stand

A physical work stand at the bench. Not modelled in larkspur.

## Ticket

The tag on a bike that names its repair. Printed at intake.

## Work log

The append-only log of signed entries that every component reads. It is the
source of truth for anything more than one component or person needs to
see. Every entry is signed by its author's key; the only entries signed by
someone other than the person they quote are courtesy entries.
Code: `internal/worklog`; the `worklog_entries` table is a mirror of the
log for querying, not a second source.

## Work log store

The component that stores and serves work log entries and checks their
signatures. Code: `internal/worklog`.
