#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
if [[ -e .git ]]; then
  echo 'ERROR: .git already exists. Starter phase is not rerunnable.' >&2
  exit 1
fi
git init -b main
git add .gitignore pom.xml src/main src/test
git commit -m 'orchin beldev'
echo 'Starter saved. stage files and scripts intentionally not committed yet.'
