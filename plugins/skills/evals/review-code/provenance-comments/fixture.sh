#!/usr/bin/env bash
# Copies the static Rust fixture into the agent's throwaway workspace. The
# skill is not injected: the with arm gets it from the plugin, the without arm
# gets nothing, so the delta measures the skill.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cp -R "$here/resources/." .
