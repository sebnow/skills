#!/usr/bin/env bash
# Copies the stockroom app, as of the tip of its low-stock-badges branch,
# into the workspace. branch.log holds the branch's two commits, branch.diff
# its diff against main, and test-run.txt the user's local pytest run, the
# same suite .github/workflows/ci.yml runs on every pull request.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cp -R "$here/resources/." .
