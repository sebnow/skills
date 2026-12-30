package worklog

// Entry is one signed entry in the work log.
type Entry struct {
	ID     string
	Repair string
	Kind   string // "note", "ready", "courtesy", "part-used", ...
	Source string // set only on courtesy entries: the customer quoted
	Body   string
	Author string
	Sig    []byte
}
