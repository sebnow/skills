#!/usr/bin/env bash
# Copies the jobs service, as of the tip of its retry-dead-letter branch,
# into the workspace. branch.log holds the branch's commits and branch.diff
# its diff against main: failed jobs now retry before going to a
# dead-letter table.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cp -R "$here/resources/." .
