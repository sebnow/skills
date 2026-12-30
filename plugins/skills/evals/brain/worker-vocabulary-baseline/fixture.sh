#!/usr/bin/env bash
# Copies the larkspur stub shared by the worker-vocabulary cases into the
# workspace: README, glossary, roadmap, ADR 9 and a thin code tree with the
# files the scout cites.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cp -R "$here/../worker-vocabulary-resources/." .
