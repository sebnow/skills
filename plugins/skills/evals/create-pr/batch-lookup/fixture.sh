#!/usr/bin/env bash
# Copies the stockroom repository, as of the tip of its batch-stock-lookup
# branch, into the workspace. branch.log holds the branch's two commits and
# branch.diff its diff against main: they replace a per-item stock query in
# the low-stock report with one batched query.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cp -R "$here/resources/." .
