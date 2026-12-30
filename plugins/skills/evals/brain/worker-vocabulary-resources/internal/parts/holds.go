package parts

// Hold reserves parts for one bench session until it uses or releases them.
type Hold struct {
	JobID    string
	Part     string
	Quantity int
}
