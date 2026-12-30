package store

// migrations lists the schema changes in order. Each runs once.
var migrations = []string{
	// 1: repairs taken in at the front desk.
	`CREATE TABLE repairs (
		id          TEXT PRIMARY KEY,
		ticket      TEXT NOT NULL UNIQUE,
		customer    TEXT NOT NULL,
		taken_in_at TIMESTAMP NOT NULL,
		collected_at TIMESTAMP
	)`,
	// 2: work log entries, mirrored from the work log for querying.
	`CREATE TABLE worklog_entries (
		id        TEXT PRIMARY KEY,
		repair_id TEXT NOT NULL,
		author    TEXT NOT NULL,
		kind      TEXT NOT NULL,
		body      TEXT NOT NULL,
		signature TEXT NOT NULL
	)`,
	`CREATE INDEX worklog_entries_repair ON worklog_entries (repair_id)`,
	// 3: jobs. A job is a bench session: one mechanic on one repair.
	`CREATE TABLE jobs (
		id          TEXT PRIMARY KEY,
		repair_id   TEXT NOT NULL REFERENCES repairs (id),
		mechanic    TEXT NOT NULL,
		cursor      TEXT,
		started_at  TIMESTAMP NOT NULL,
		ended_at    TIMESTAMP
	)`,
	// 4: parts holds, one row per part a job has on hold.
	`CREATE TABLE job_holds (
		job_id   TEXT NOT NULL REFERENCES jobs (id),
		part     TEXT NOT NULL,
		quantity INTEGER NOT NULL
	)`,
}
