package bench

import "time"

// Job is a bench session: one mechanic working on one repair. The code says
// "job"; docs/glossary.md says "bench session".
type Job struct {
	ID        string
	RepairID  string
	Mechanic  string
	Cursor    string // last work log entry this session has read
	StartedAt time.Time
	EndedAt   *time.Time
}
