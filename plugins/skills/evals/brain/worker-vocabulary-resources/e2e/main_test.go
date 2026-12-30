package e2e

import (
	"os"
	"os/exec"
	"testing"
)

// TestMain loads sample data through the production APIs before the tests.
func TestMain(m *testing.M) {
	if err := exec.Command("go", "run", "../cmd/backfill", "--days", "7").Run(); err != nil {
		panic(err)
	}
	os.Exit(m.Run())
}
