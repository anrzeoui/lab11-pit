#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
ROOT="$PWD"
SOURCE_FILE='src/main/java/mn/edu/must/sqat/ScholarshipCalculator.java'
TEST_FILE='src/test/java/mn/edu/must/sqat/ScholarshipCalculatorTest.java'
mkdir -p results screenshots docs
require_file() { test -s "$1" || { echo "ERROR: Missing $1" >&2; exit 1; }; }
require_clean_main() {
  if test -n "$(git status --porcelain -- "$SOURCE_FILE")"; then
    echo "ERROR: src/main has local changes. Restore after checking: git restore '$SOURCE_FILE'" >&2
    exit 1
  fi
}
verify_source_original() {
  if ! git diff --quiet "$(git rev-list --max-parents=0 HEAD)" HEAD -- "$SOURCE_FILE"; then
    echo "ERROR: src/main was changed in a commit" >&2
    exit 1
  fi
  require_clean_main
}
mvnlog() {
  local out="$1"; shift
  echo "RUNNING Maven -> $out"
  mvn -B -Dstyle.color=never --no-transfer-progress "$@" 2>&1 | tee "$out"
}
pit_report_path() {
  find target/pit-reports -name mutations.xml -type f -printf '%T@ %p\n' 2>/dev/null | sort -rn | head -1 | cut -d' ' -f2-
}
collect_pit_xml() {
  local tag="$1" xml
  xml="$(pit_report_path)"
  if [[ ! -f "$xml" ]]; then
    echo "ERROR: no mutations.xml. Need PIT XML outputFormats in pom.xml" >&2
    exit 1
  fi
  cp "$xml" "results/pit-${tag}-mutations.xml"
  python3 scripts/analyze_mutants.py "results/pit-${tag}-mutations.xml" "docs/survivors-${tag}.md" "results/pit-${tag}-summary.json" "results/pit-${tag}.txt"
}
