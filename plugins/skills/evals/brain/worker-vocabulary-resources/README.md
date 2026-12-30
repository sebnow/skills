# larkspur

larkspur tracks the work of a community bike workshop: bikes taken in at the
front desk, the mechanics who work on them at the bench, and the parts they
use. Everything more than one part of the workshop needs to see is written to
the work log, an append-only log of signed entries.

The words this README uses (repair, bench session, work log, courtesy entry)
are defined in [docs/glossary.md](docs/glossary.md).

## Components

- **Front desk** (`internal/frontdesk`): takes bikes in, hands them back,
  sends collection notices. Clerks and customers use it.
- **Bench app** (`internal/bench`): what a mechanic uses during a bench
  session: the repair's log, parts holds, notes.
- **Work log store** (`internal/worklog`): stores and serves work log
  entries and checks their signatures.
- **Parts store** (`internal/parts`): stock levels and parts holds.

All four run in one process, `larkspurd`, which also serves the HTTP API.

## Running locally

```sh
go run ./cmd/larkspurd --data ./var
```

### Sample data

`cmd/backfill` is a CLI that loads sample data for local end-to-end testing:
repairs, bench sessions, parts holds and work log entries for a week of a
small workshop. It writes only through the front desk and bench HTTP APIs,
the same calls production clients make, so the data it loads takes the
production path. Anything it writes that production would not write is a
bug in backfill.

```sh
go run ./cmd/backfill --api http://localhost:7480 --days 7
```

The end-to-end tests in `e2e/` run backfill first.

## Records

Decisions are recorded as ADRs in `docs/adr/`. Planned work is in
`docs/roadmap.md`.
