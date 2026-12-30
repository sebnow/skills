// Command backfill loads sample data for local end-to-end tests: a week of
// a small workshop's repairs, bench sessions, parts holds and work log
// entries. It writes only through the front desk and bench HTTP APIs, the
// calls production clients make. See README.md, "Sample data".
package main

import (
	"flag"
	"log"

	"example.com/larkspur/internal/sample"
)

func main() {
	api := flag.String("api", "http://localhost:7480", "larkspurd API address")
	days := flag.Int("days", 7, "days of sample data to load")
	flag.Parse()
	if err := sample.Load(*api, *days); err != nil {
		log.Fatal(err)
	}
}
