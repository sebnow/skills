package frontdesk

import (
	"time"

	"example.com/larkspur/internal/worklog"
)

// cutover is when 2.0 went live. Repairs taken in before it have customers
// with no key; see docs/adr/0009-courtesy-entries.md.
var cutover = time.Date(2025, 3, 3, 0, 0, 0, 0, time.UTC)

// recordNote writes a customer's note on a repair to the work log.
func (d *Desk) recordNote(r Repair, note string) error {
	if r.TakenInAt.Before(cutover) {
		// Courtesy entry: signed with the front desk key, naming the
		// customer as the note's source.
		return d.log.Append(worklog.Entry{
			Repair: r.ID,
			Kind:   "courtesy",
			Source: r.Customer,
			Body:   note,
		}, d.deskKey)
	}
	return ErrCustomerSigns
}
